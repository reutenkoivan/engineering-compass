"""Run multiple evaluation turns in one ephemeral Codex App Server thread."""

import json
from queue import Empty, Queue
import subprocess
from threading import Thread
from time import monotonic


class CodexSession:
    def __init__(self, executable, workspace, state_dir, model, timeout,
                 sandbox="read-only", dynamic_tool=None, multi_agent_v2=False):
        self.workspace = workspace
        self.model = model
        self.timeout = timeout
        self.sandbox = sandbox
        self.dynamic_tool = dynamic_tool
        self.command = [
            executable, "app-server", "--listen", "stdio://", "--disable", "hooks",
            "-c", 'web_search="disabled"', "-c", "mcp_servers={}",
            "-c", f"sqlite_home={json.dumps(str(state_dir))}",
            "-c", f"log_dir={json.dumps(str(state_dir))}",
        ]
        if multi_agent_v2:
            self.command += ["--enable", "multi_agent_v2"]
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
            initialize = {"clientInfo": {"name": "compass-workflow", "version": "1.0.0"}}
            thread = {"cwd": str(self.workspace), "model": self.model, "sandbox": self.sandbox,
                      "approvalPolicy": "never", "ephemeral": True}
            if self.dynamic_tool:
                initialize["capabilities"] = {"experimentalApi": True}
                thread["dynamicTools"] = [self.dynamic_tool[0]]
            self._request("initialize", initialize)
            self._write({"method": "initialized"})
            result = self._request("thread/start", thread)
            self.thread_id = result["thread"]["id"]
            self.actual_model = result.get("model")
            self.actual_sandbox = result.get("sandbox")
            self.actual_multi_agent_mode = result.get("multiAgentMode")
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
        while True:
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
            if "id" not in message or "method" not in message:
                return message
            if message["method"] != "item/tool/call" or not self.dynamic_tool:
                raise RuntimeError(f"Unexpected Codex server request: {message['method']}")
            self._answer_dynamic_tool(message)

    def _answer_dynamic_tool(self, message):
        specification, call = self.dynamic_tool
        params = message["params"]
        if params["threadId"] != self.thread_id or params["tool"] != specification["name"]:
            raise RuntimeError("Unexpected executor or dynamic tool")
        try:
            data = call(params["arguments"])
        except ValueError as error:
            result = {"success": False, "errorMessage": str(error)}
        else:
            result = {"success": True, "contentItems": [{"type": "inputText", "text": json.dumps(data)}]}
        self._write({"id": message["id"], "result": result})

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

    def turn(self, prompt, skill=None):
        deadline = monotonic() + self.timeout
        events = []
        before = self.input_tokens
        inputs = [{"type": "text", "text": prompt, "text_elements": []}]
        if skill is not None:
            inputs.append({"type": "skill", "name": skill.parent.name, "path": str(skill)})
        result = self._request("turn/start", {
            "threadId": self.thread_id, "effort": "low",
            "input": inputs,
        }, events, deadline)
        turn_id = result["turn"]["id"]
        messages, commands = [], []
        self.last_call_input_tokens = []
        usage = {}
        while True:
            event = events.pop(0) if events else self._receive(deadline)
            params = event.get("params", {})
            executor = params.get("threadId")
            if not executor:
                continue
            primary = executor == self.thread_id
            method = event.get("method")
            if primary and method == "turn/completed" and params["turn"]["id"] == turn_id:
                if params["turn"]["status"] != "completed" or not messages:
                    raise RuntimeError(f"Codex turn finished with status {params['turn']['status']} and no usable result")
                if sum(self.last_call_input_tokens) != self.input_tokens - before:
                    self.last_call_input_tokens = None
                return messages, self.input_tokens - before, commands
            if primary and params.get("turnId") != turn_id:
                continue
            if not primary and method == "turn/started":
                commands.append({"event": "executor_started", "executor": executor,
                                 "turn": params["turn"]["id"]})
            if not primary and method == "turn/completed":
                commands.append({"event": "executor_completed", "executor": executor,
                                 "turn": params["turn"]["id"], "status": params["turn"]["status"]})
            if method == "thread/tokenUsage/updated":
                token_usage = params["tokenUsage"]
                total = token_usage["total"]["inputTokens"]
                if primary and total > self.input_tokens:
                    self.last_call_input_tokens.append(token_usage.get("last", {}).get("inputTokens", 0))
                    self.input_tokens = total
                elif not primary and total != usage.get(executor):
                    usage[executor] = total
                    commands.append({"event": "token_usage", "executor": executor,
                                     "turn": params.get("turnId"), "input_tokens_total": total})
            elif method in {"item/started", "item/completed"}:
                item = params["item"]
                attribution = {} if primary else {"executor": executor, "turn": params.get("turnId")}
                if item["type"] == "collabAgentToolCall":
                    commands.append({"event": "collaboration", **attribution, "call": item})
                    continue
                if item["type"] == "commandExecution" and method == "item/started":
                    commands.append({**attribution, "event": "started", "call_id": item["id"],
                                     "command": item["command"], "cwd": item.get("cwd")})
                if method != "item/completed":
                    continue
                if item["type"] == "agentMessage" and primary:
                    messages.append(item["text"])
                    commands.append({"event": "assistant_message", "text": item["text"]})
                elif item["type"] == "agentMessage":
                    commands.append({"event": "executor_result", **attribution, "text": item["text"],
                                     "phase": item.get("phase")})
                elif item["type"] == "userMessage" and not primary:
                    content = "\n".join(part["text"] for part in item.get("content", [])
                                        if part.get("type") == "text")
                    if content:
                        commands.append({"event": "executor_input", **attribution, "text": content})
                elif item["type"] == "commandExecution":
                    commands.append({
                        **attribution, "event": "completed", "call_id": item["id"],
                        "command": item["command"], "exit_code": item["exitCode"],
                        "read_paths": [action["path"] for action in item["commandActions"]
                                       if action["type"] == "read"],
                        "cwd": item["cwd"], "output": item["aggregatedOutput"],
                    })
                elif item["type"] == "contextCompaction":
                    commands.append({"event": "context_compaction", **attribution})
                elif item["type"] == "subAgentActivity":
                    commands.append({"event": "executor_activity", **attribution, "activity": item})
