"""Resolve observed Compass reads and check per-turn routing expectations."""

from collections import Counter
from fnmatch import fnmatchcase
from pathlib import Path
import re
import shlex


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


def rule_reads(commands, workspace):
    skill = (workspace / ".agents/skills/engineering-compass").resolve()
    files = set(skill.rglob("*.md"))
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
            for command, *args in shell_statements(record["command"]):
                verb = Path(command).name
                if verb == "cd" and len(args) == 1:
                    cwd = (cwd / args[0]).resolve()
                elif verb in {"cat", "head", "tail", "nl", "sed", "awk", "grep", "rg"}:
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


def trace_reads(commands, workspace, prior):
    skill = workspace / ".agents/skills/engineering-compass"
    references, complete, order_findings = [], [], []
    available = set(prior)
    compacted = False
    complete_read_bytes = 0
    for record in commands:
        if record.get("event") == "context_compaction":
            available.clear()
            compacted = True
            continue
        output = record.get("output") or ""
        attempted = rule_reads([record], workspace)
        paths = attempted if attempted or not output else rule_reads([{**record, "exit_code": 0}], workspace)
        references.extend(attempted)
        unnumbered = re.sub(r"(?m)^[ \t]*\d+\t", "", output)
        completed_here = []
        for path in dict.fromkeys(paths):
            text = (skill / path).read_text(encoding="utf-8").rstrip()
            occurrences = max(output.count(text), unnumbered.count(text)) if text else 0
            if not occurrences:
                continue
            if path not in attempted:
                references.append(path)
            parts = Path(path).parts
            if parts[0] == "rules" and len(parts) > 2:
                parent = f"rules/{parts[1]}.md"
                if (skill / parent).is_file() and parent not in available:
                    order_findings.append(f"Owning entry not read before child: {parent} → {path}")
            completed_here.extend([path] * occurrences)
            complete_read_bytes += len(text.encode("utf-8")) * occurrences
        complete.extend(completed_here)
        available.update(completed_here)
    return {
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
