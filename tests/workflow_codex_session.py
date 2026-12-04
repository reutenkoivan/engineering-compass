"""Run multiple evaluation turns in one ephemeral Codex App Server thread."""

import json
from queue import Empty, Queue
import subprocess
from threading import Thread
from time import monotonic


class CodexSession:
    def __init__(self, executable, workspace, state_dir, model, timeout):
        self.workspace = workspace
        self.model = model
        self.timeout = timeout
        self.command = [
            executable, "app-server", "--listen", "stdio://", "--disable", "hooks",
            "-c", 'web_search="disabled"', "-c", "mcp_servers={}",
            "-c", f"sqlite_home={json.dumps(str(state_dir))}",
            "-c", f"log_dir={json.dumps(str(state_dir))}",
        ]
        self.inbox = Queue()
        self.request_id = 0
        self.input_tokens = 0

    def __enter__(self):
        self.process = subprocess.Popen(
            self.command, cwd=self.workspace, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
        )
        self.reader = Thread(target=self._collect_lines, daemon=True)
        self.reader.start()
        try:
            self._request("initialize", {"clientInfo": {"name": "compass-workflow", "version": "1.0.0"}})
            self._write({"method": "initialized"})
            result = self._request("thread/start", {
                "cwd": str(self.workspace), "model": self.model, "sandbox": "read-only",
                "approvalPolicy": "never", "ephemeral": True,
            })
            self.thread_id = result["thread"]["id"]
        except BaseException:
            self.__exit__(None, None, None)
            raise
        return self

    def __exit__(self, *_):
        try:
            self.process.stdin.close()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
        finally:
            self.reader.join(timeout=5)
            self.process.stdout.close()

    def _collect_lines(self):
        try:
            for line in self.process.stdout:
                self.inbox.put(line)
        finally:
            self.inbox.put(None)

    def _write(self, message):
        self.process.stdin.write(json.dumps(message) + "\n")
        self.process.stdin.flush()

    def _receive(self, deadline):
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise TimeoutError("Codex App Server did not complete the request in time")
        try:
            line = self.inbox.get(timeout=remaining)
        except Empty as exc:
            raise TimeoutError("Codex App Server did not complete the request in time") from exc
        if line is None:
            raise RuntimeError("Codex App Server closed the session")
        message = json.loads(line)
        if "id" in message and "method" in message:
            raise RuntimeError(f"Unexpected Codex server request: {message['method']}")
        return message

    def _request(self, method, params, notifications=None, deadline=None):
        deadline = deadline if deadline is not None else monotonic() + self.timeout
        self.request_id += 1
        self._write({"id": self.request_id, "method": method, "params": params})
        while True:
            event = self._receive(deadline)
            if event.get("id") == self.request_id:
                if "error" in event:
                    raise RuntimeError(f"Codex {method} failed (code {event['error'].get('code')})")
                return event["result"]
            if notifications is not None:
                notifications.append(event)

    def turn(self, prompt):
        deadline = monotonic() + self.timeout
        events = []
        before = self.input_tokens
        result = self._request("turn/start", {
            "threadId": self.thread_id, "effort": "low",
            "input": [{"type": "text", "text": prompt, "text_elements": []}],
        }, events, deadline)
        turn_id = result["turn"]["id"]
        messages, commands = [], []
        while True:
            event = events.pop(0) if events else self._receive(deadline)
            params = event.get("params", {})
            if params.get("threadId") != self.thread_id:
                continue
            method = event.get("method")
            if method == "turn/completed" and params["turn"]["id"] == turn_id:
                if params["turn"]["status"] != "completed" or not messages:
                    raise RuntimeError(f"Codex turn finished with status {params['turn']['status']} and no usable result")
                return messages, self.input_tokens - before, commands
            if params.get("turnId") != turn_id:
                continue
            if method == "thread/tokenUsage/updated":
                self.input_tokens = params["tokenUsage"]["total"]["inputTokens"]
            elif method == "item/completed":
                item = params["item"]
                if item["type"] == "agentMessage":
                    messages.append(item["text"])
                elif item["type"] == "commandExecution":
                    commands.append({
                        "command": item["command"], "exit_code": item["exitCode"],
                        "read_paths": [action["path"] for action in item["commandActions"]
                                       if action["type"] == "read"],
                        "cwd": item["cwd"], "output": item["aggregatedOutput"],
                    })
                elif item["type"] == "contextCompaction":
                    commands.append({"event": "context_compaction"})
