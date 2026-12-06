"""Resolve observed Compass reads and check per-turn routing expectations."""

from collections import Counter, defaultdict
from fnmatch import fnmatchcase
from hashlib import sha256
from pathlib import Path
import re
import shlex


RULE_SUFFIXES = {".md", ".yaml"}
GRAPH_LINE = re.compile(r"(?m)^\s*(?:↳\s*)?[●◆○✓]\s")


READ_COMMANDS = {"cat", "head", "tail", "nl", "sed", "awk", "grep", "rg"}


def expand_braces(operand):
    match = re.search(r"\{([^{}]+)\}", operand)
    if match is None:
        yield operand
        return
    for part in match[1].split(","):
        yield from expand_braces(operand[:match.start()] + part + operand[match.end():])


def shell_statements(command):
    outer = shlex.split(command)
    if len(outer) == 3 and Path(outer[0]).name in {"bash", "sh", "zsh"} and "c" in outer[1]:
        command = outer[2]
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    statement = []
    for token in lexer:
        if token and set(token) <= set(";&|\n"):
            if statement:
                yield statement
                statement = []
        else:
            statement.append(token)
    if statement:
        yield statement


def read_statements(command):
    statements = iter(shell_statements(command))
    for statement in statements:
        if statement[0] != "for":
            yield statement
            continue

        # Recognize static file-list loops without running commands or evaluating
        # shell expressions. Full reads still require matching tool output.
        body = []
        depth = 1
        for part in statements:
            verb = part[1:2] if part[0] == "do" else part[:1]
            if verb and verb[0] in {"for", "while", "until", "select"}:
                depth += 1
            elif verb == ["done"]:
                depth -= 1
                if not depth:
                    break
            body.append(part)
        if depth or statement[2:3] != ["in"] or not body or body[0][0] != "do":
            continue
        variable, values = statement[1], statement[3:]
        if not re.fullmatch(r"[a-zA-Z_]\w*", variable) or any(re.search(r"[$`~]", value) for value in values):
            continue
        body[0] = body[0][1:]
        commands = [part for part in body if part]
        if any(Path(part[0]).name not in READ_COMMANDS | {"echo", "printf"} for part in commands):
            continue
        reference = re.compile(r"\$\{" + variable + r"\}|\$" + variable + r"(?!\w)")
        for value in values:
            for expanded in expand_braces(value):
                for verb, *args in commands:
                    yield [verb, *(reference.sub(lambda _: expanded, arg) for arg in args)]


def skill_sources(skill):
    return {path for path in skill.rglob("*") if path.suffix in RULE_SUFFIXES and path.is_file()}


def source_digest(source):
    return sha256(source.read_bytes()).hexdigest()


def rule_reads(commands, workspace):
    skill = (workspace / ".agents/skills/engineering-compass").resolve()
    files = skill_sources(skill)
    observed = []

    def paths(cwd, operand):
        for expanded in expand_braces(operand):
            pattern = (cwd / expanded).resolve().as_posix()
            for path in sorted(files):
                if path.match(pattern):
                    yield path.relative_to(skill).as_posix()

    for record in commands:
        if record.get("exit_code") != 0:
            continue
        cwd = Path(record.get("cwd") or workspace)
        reads = []
        try:
            for command, *args in read_statements(record["command"]):
                verb = Path(command).name
                if verb == "cd" and len(args) == 1:
                    cwd = (cwd / args[0]).resolve()
                elif verb in READ_COMMANDS:
                    if verb == "rg" and "--files" in args:
                        continue
                    for operand in args:
                        if not operand.startswith("-"):
                            reads.extend(paths(cwd, operand))
        except ValueError:
            pass
        for path in record.get("read_paths", []):
            for name in paths(Path(record.get("cwd") or workspace), path):
                if name not in reads:
                    reads.append(name)
        observed.extend(reads)
    return observed


def trace_reads(commands, workspace, prior, prior_by_executor=None):
    skill = workspace / ".agents/skills/engineering-compass"
    grouped = defaultdict(list, {"main": []})
    for record in with_observed_handoffs(commands, skill):
        grouped[record.get("executor", "main")].append(record)
    prior_by_executor = prior_by_executor or {}
    for executor in prior_by_executor:
        grouped.setdefault(executor, [])
    traces = {
        executor: trace_executor(records, workspace, skill, prior if executor == "main"
                                 else prior_by_executor.get(executor, ()), executor)
        for executor, records in grouped.items()
    }
    return {**traces["main"], "by_executor": traces}


def with_observed_handoffs(records, skill):
    # A completed dispatch supplies the verified recipient. A spawn prompt
    # initializes its new executor. Input to an existing executor can arrive
    # while it works, so count it only once delivery completes.
    completed = {}
    for record in records:
        if record.get("event") != "collaboration":
            continue
        call = record["call"]
        if call["status"] == "completed" and call["tool"] in {
            "spawnAgent", "sendInput", "sendMessage", "followupTask",
        } and call.get("prompt") and call.get("receiverThreadIds"):
            completed[call["id"]] = call
    for record in records:
        yield record
        if record.get("event") != "collaboration":
            continue
        event = record["call"]
        if event["tool"] != "spawnAgent" and event["status"] != "completed":
            continue
        call = completed.pop(event["id"], None)
        if not call:
            continue
        files = {}
        for path in sorted(skill_sources(skill)):
            content = path.read_text(encoding="utf-8").rstrip()
            if content and content in call["prompt"]:
                files[path.relative_to(skill).as_posix()] = content
        for receiver in call["receiverThreadIds"]:
            yield {"event": "handoff", "executor": receiver, "dispatch": call["id"],
                   "received_files": files}


def trace_executor(records, workspace, skill, prior, executor):
    references, complete, order_findings = [], [], []
    available = {
        path for path in prior if (skill / path).is_file()
        and (not isinstance(prior, dict) or prior[path] == source_digest(skill / path))
    }
    split_ui = (skill / "workflow/ui/progress-graph.md").is_file()
    compacted = False
    complete_read_bytes = 0
    for record in records:
        if record.get("event") == "context_compaction":
            available.clear()
            compacted = True
            continue
        if record.get("event") == "assistant_message":
            graph = "workflow/ui/progress-graph.md"
            if split_ui and GRAPH_LINE.search(record["text"]) and graph not in available:
                order_findings.append(f"Progress graph shown before full read: {graph}")
            continue
        if record.get("event") == "handoff":
            # The adapter records this only for a received, identified payload.
            # A source pointer identifies a possible read, not available text.
            for path, text in record["received_files"].items():
                source = skill / path
                if source.is_file() and text.rstrip() == source.read_text(encoding="utf-8").rstrip():
                    available.add(path)
            continue
        if "command" not in record:
            continue
        output = record.get("output") or ""
        attempted = rule_reads([record], workspace)
        paths = attempted if attempted else rule_reads([{**record, "exit_code": 0}], workspace)
        references.extend(attempted)
        unnumbered = re.sub(r"(?m)^[ \t]*\d+\t", "", output)
        completed_here = []
        classifier = "workflow/classifiers/request.md"
        if split_ui and classifier in paths and classifier not in available and paths != [classifier]:
            order_findings.append("The first classifier read must be in its own tool call")
        for path in dict.fromkeys(paths):
            parts = Path(path).parts
            parent = None
            if parts[0] == "rules" and len(parts) > 2:
                parent = f"rules/{parts[1]}.md"
            elif parts[0] == "workflow":
                if split_ui and parts[1] == "ui":
                    parent = "workflow/ui.md"
                elif executor == "main":
                    parent = ("workflow.md" if parts[1] == "classifiers" or not split_ui and parts[1] == "ui.md"
                              else "workflow/classifiers/request.md")
            if path == "rules/ui/pattern-catalog.yaml":
                parent = "rules/ui/design-system.md"
            if parent and (skill / parent).is_file() and parent not in available:
                order_findings.append(f"Owning entry not read before child: {parent} → {path}")
            text = (skill / path).read_text(encoding="utf-8").rstrip()
            occurrences = max(output.count(text), unnumbered.count(text)) if text else 0
            if occurrences and path not in attempted:
                references.append(path)
            completed_here.extend([path] * occurrences)
            complete_read_bytes += len(text.encode("utf-8")) * occurrences
        complete.extend(completed_here)
        available.update(completed_here)
    return {
        "available_digests": {path: source_digest(skill / path) for path in sorted(available)},
        "references": references, "complete_reads": complete, "available": sorted(available),
        "order_findings": order_findings, "context_compacted": compacted,
        "complete_read_bytes": complete_read_bytes,
    }


def assess_reads(expectations, reads, prior, complete=None, compacted=False):
    complete = reads if complete is None else complete
    failures = []
    for path in expectations.get("require", []):
        if path not in complete and (compacted or path not in prior):
            failures.append(f"Required full read not verified: {path}")
    for path in expectations.get("reuse", []):
        if compacted:
            failures.append(f"Rule reuse unverified after compaction: {path}")
        elif path not in prior:
            failures.append(f"Rule unavailable for reuse: {path}")
        if path in reads:
            failures.append(f"Rule read again instead of reused: {path}")
    for pattern in expectations.get("defer", []):
        for path in sorted(set(reads)):
            if fnmatchcase(path, pattern):
                failures.append(f"Rule targeted before its condition applied: {path}")
    if not compacted:
        for path, count in Counter(complete).items():
            if count > 1 and any(fnmatchcase(path, pattern) for pattern in expectations.get("once", [])):
                failures.append(f"Complete rule read repeated in the same turn: {path}")
    return failures
