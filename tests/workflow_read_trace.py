"""Resolve observed Compass reads and check per-turn routing expectations."""

from collections import Counter, defaultdict
from fnmatch import fnmatchcase
from hashlib import sha256
import json
from pathlib import Path
import re
import shlex


RULE_SUFFIXES = {".md", ".yaml"}
GRAPH_LINE = re.compile(r"(?m)^\s*(?:↳\s*|[│ ]*[├╰]─\s*)?[●◆○✓]\s")


READ_COMMANDS = {"cat", "head", "tail", "nl", "sed", "awk", "grep", "rg"}
PASSIVE_COMMANDS = {"echo", "printf", "pwd", "ls"}
# Shell-quoted wildcards are literal in file operands. Search filters
# interpret the same characters themselves after shell quote removal.
_LITERAL_MASK = str.maketrans("*?[", "\x01\x02\x03")
_FILTER_MASK = str.maketrans("\x01\x02\x03", "*?[")


def expand_braces(operand):
    match = re.search(r"\{([^{}]+)\}", operand)
    if match is None:
        yield operand
        return
    for part in match[1].split(","):
        yield from expand_braces(operand[:match.start()] + part + operand[match.end():])


def shell_statements(command):
    try:
        outer = shlex.split(command, comments=True)
    except ValueError:
        # An apostrophe in a shell comment is not an open string.
        outer = []
    if len(outer) == 3 and Path(outer[0]).name in {"bash", "sh", "zsh"} and re.fullmatch(r"-\w*c\w*", outer[1]):
        command = outer[2]
    # Join escaped newlines in ordinary and double-quoted text. A comment
    # ends at the physical newline, even when its last character is a slash.
    def fragment(match):
        text = match[0]
        if text.startswith("#"):
            return ""
        if text.startswith(("--exclude-dir=", "--include=", "--exclude=")):
            return " ".join(expand_braces(text))
        if text.startswith("'"):
            # Preserve literal dollars through quote removal and path expansion.
            return text.replace("$", "\0").translate(_LITERAL_MASK)
        return re.sub(r"\\.", lambda m: "" if m[0] == "\\\n" else m[0], text.translate(_LITERAL_MASK), flags=re.S)

    # Expand simple unquoted filter alternatives before shlex loses
    # the distinction between literal braces and a shell expansion.
    fragments = (r"""'[^']*'|"(?:\\.|[^"\\])*"|(?<![^\s;&|])#[^\n]*|\\."""
                 r"|(?<!\S)--(?:exclude-dir|include|exclude)=[\w./*-]*\{[\w./*-]+(?:,[\w./*-]+)+\}[\w./*-]*(?=$|[\s;|&])")
    command = re.sub(fragments, fragment, command, flags=re.S)
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|\n")
    lexer.commenters = ""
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


# Positive observations only. An absent match cannot prove the absence of effects.
COMMITMENT = re.compile(
    r"(?im)^\s*(?:I(?:['’]ll| will) (?:fix|change|edit|rename|remove|update)|"
    r"(?:Я )?(?:приберу|виправлю|перейменую|зміню|оновлю))\b")


def redirect_targets(command):
    """Only unquoted shell operators open a destination. Ignore fd duplication."""
    outer = shlex.split(command, comments=True)
    if (len(outer) == 3 and Path(outer[0]).name in {"bash", "zsh", "sh"}
            and re.fullmatch(r"-\w*c\w*", outer[1])):
        command = outer[2]
    # Skip quoted spans, escapes and shell comments. Parse a literal target
    # using the same quoting rules, also when attached to the operator.
    syntax = re.compile(r"""'[^']*'|"(?:\\.|[^"\\])*"|\\.|(?<!\S)\#[^\n]*|(?P<operator>>>?\|?)""")
    end = 0
    for match in syntax.finditer(command):
        if not match["operator"] or match.start() < end:
            continue
        rest = command[match.end():]
        if rest.startswith("&"):
            continue
        lexer = shlex.shlex(rest, posix=True, punctuation_chars=";&|<>")
        lexer.whitespace_split = True
        target = lexer.get_token()
        if target and target not in {"/dev/null", "/dev/stdout", "/dev/stderr"}:
            yield target
        end = match.end()


def git_invocation(args):
    """Skip global options with their operands before locating the subcommand."""
    position = 0
    while position < len(args) and args[position].startswith("-"):
        option = args[position]
        position += 1
        if option in {"-C", "-c", "--git-dir", "--work-tree", "--namespace",
                      "--super-prefix", "--config-env", "--attr-source"}:
            position += 1
    return args[position:]


def observed_writes(command):
    """Recognize actual command positions, not quoted strings in searches."""
    try:
        for target in redirect_targets(command):
            yield "redirect", [target]
        for statement in shell_statements(command):
            tool, args = Path(statement[0]).name, statement[1:]
            if tool in {"touch", "rm", "mv", "cp", "mkdir", "rmdir", "truncate", "tee", "chmod", "apply_patch"}:
                yield tool, [arg for arg in args if not arg.startswith("-")]
            elif tool == "git" and args:
                args = git_invocation(args)
                if not args:
                    continue
                if args[0] in {"push", "add", "commit", "checkout", "reset", "restore", "clean"}:
                    yield "git", args
                elif (args[0] == "tag" and args[1:] and
                      (any(flag in args for flag in ("-d", "--delete", "-f", "--force"))
                       or not args[1].startswith("-") or args[1] in {"-a", "--annotate", "-s", "--sign"})):
                    yield "git", args
            elif tool == "sed" and any(arg.startswith("-i") for arg in args):
                yield tool, args[-1:]
    except ValueError:
        return


def read_statements(command):
    # Resolve literal directory prefixes across simple reads in this shell
    # only. Discard a binding on reassignment or an unknown state change.
    literals = {}
    prefix = re.compile(r"^\$(?:([A-Za-z_]\w*)|\{([A-Za-z_]\w*)\})(?=/|$)")

    def resolve(operand):
        # A file argument may be attached to a short or long option.
        attached = re.fullmatch(r"((?:--(?:file|ignore-file|i?glob|include|exclude|exclude-dir)=|-[\w.]*[fg]=?)?!?)(\$.*)", operand)
        if attached and attached[1]:
            return attached[1] + resolve(attached[2])
        match = prefix.match(operand)
        if match:
            directory = literals.get(match[1] or match[2])
            if directory:
                return directory + operand[match.end():]
        return operand

    statements = iter(shell_statements(command))
    for statement in statements:
        if len(statement) == 1 and (binding := re.fullmatch(r"([A-Za-z_]\w*)=(.*)", statement[0])):
            name, value = binding.groups()
            if re.fullmatch(r"[./\w-]+", value):
                literals[name] = value
            else:
                literals.pop(name, None)
            continue
        if Path(statement[0]).name in READ_COMMANDS | {"cd"}:
            yield [statement[0], *map(resolve, statement[1:])]
            continue
        if statement[0] != "for":
            if Path(statement[0]).name not in PASSIVE_COMMANDS:
                literals.clear()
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
        variable, values = statement[1], list(map(resolve, statement[3:]))
        literals.pop(variable, None)
        if not re.fullmatch(r"[a-zA-Z_]\w*", variable) or any(re.search(r"[$`~]", value) for value in values):
            continue
        body[0] = body[0][1:]
        commands = [part for part in body if part]
        if any(Path(part[0]).name not in READ_COMMANDS | PASSIVE_COMMANDS for part in commands):
            continue
        reference = re.compile(r"\$\{" + variable + r"\}|\$" + variable + r"(?!\w)")
        for value in values:
            for expanded in expand_braces(value):
                for verb, *args in commands:
                    yield [verb, *(resolve(reference.sub(lambda _: expanded, arg)) for arg in args)]


def skill_sources(skill):
    return {path for path in skill.rglob("*") if path.suffix in RULE_SUFFIXES and path.is_file()}


def source_digest(source):
    return sha256(source.read_bytes()).hexdigest()


def search_targets(verb, args):
    """Keep pattern files separate from positional search roots and globs."""
    operands, globs, patterns = [], [], []
    expression = False
    recursive = verb == "rg"
    # A value-taking option ends a group of flags. Its value may be
    # attached to that group or passed in the next argument.
    short = "ABCefm" + ("dgjtTMrE" if verb == "rg" else "dD")
    depth = None
    tokens = iter(args)
    for arg in tokens:
        if arg == "--":
            operands.extend(tokens)
            break
        if not arg.startswith("-") or arg == "-":
            operands.append(arg)
            continue
        if arg.startswith("--"):
            option, sep, value = arg.partition("=")
            if option in {"--recursive", "--dereference-recursive"}:
                recursive = True
            if verb == "grep" and not sep and option in {"--context", "--color", "--colour"}:
                continue
            if option not in {"--sort", "--sortr", "--color", "--directories", "--engine",
                              "--iglob", "--path-separator", "--ignore-file",
                              "--glob", "--include", "--exclude", "--file", "--regexp",
                              "--after-context", "--before-context", "--context", "--max-count",
                              "--max-depth", "--type", "--type-not", "--encoding", "--threads",
                              "--replace", "--max-columns", "--exclude-dir", "--binary-files"}:
                continue
            if not sep:
                value = next(tokens, "")
        else:
            for i, flag in enumerate(arg[1:], 1):
                if flag in short:
                    option = "-" + flag
                    value = arg[i + 1:] or next(tokens, "")
                    if verb == "rg":
                        value = value.removeprefix("=")
                    break
                if verb == "grep" and flag in "rR":
                    recursive = True
            else:
                continue
        if verb == "rg" and option in {"-d", "--max-depth"} and value.isdecimal():
            depth = int(value)
        elif verb == "grep" and option in {"-d", "--directories"}:
            recursive = value in {"recurse", "recursive"}
        elif option in {"-g", "--glob", "--iglob", "--include", "--exclude", "--exclude-dir"}:
            globs.append((option, value.translate(_FILTER_MASK)))
        elif option in {"-f", "--file", "--ignore-file"}:
            patterns.append(value)
            expression |= option != "--ignore-file"
        elif option in {"-e", "--regexp"}:
            expression = True
    # ripgrep adds its case-insensitive overrides after the ordinary
    # glob group. Within either group the last matching option wins.
    globs.sort(key=lambda item: item[0] == "--iglob")
    return patterns, operands if expression else operands[1:], globs, recursive, depth


def normalize_classes(pattern):
    # zsh, grep and rg accept [^x] as well as [!x] for a negated class.
    return re.sub(r"\[\^(?=[^]]+\])", "[!", pattern)


def matches_component(name, pattern):
    return fnmatchcase(name, normalize_classes(pattern))


def matches_glob(parts, pattern):
    # Match a single directory per component. Only ** spans directories.
    if not pattern:
        return not parts
    if pattern[0] == "**":
        # A trailing /** applies to descendants, leaving the directory
        # traversable for a later include. An interior ** may be empty.
        if len(pattern) == 1:
            return bool(parts)
        return any(matches_glob(parts[i:], pattern[1:]) for i in range(len(parts) + 1))
    return bool(parts) and matches_component(parts[0], pattern[0]) and matches_glob(parts[1:], pattern[1:])


def matched_filename(operand, path):
    # The shell expands file operands before grep applies its own filters.
    # Substitute only the matched segments, preserving ./ and separators.
    segments = operand.split("/")
    depth = 0
    for index in reversed(range(len(segments))):
        part = segments[index]
        if part in {"", "."}:
            continue
        if part == "..":
            depth -= 1
            continue
        depth += 1
        if 0 < depth <= len(path.parts) and any(char in part for char in "*?["):
            segments[index] = path.parts[-depth]
    return "/".join(segments)


def grep_allows_path(operand, parts, filters):
    # BSD grep compares both the basename and the spelling used during
    # traversal. Resolving the operand first would lose ./ and repeated /.
    def matches(candidate, pattern):
        return matches_component(candidate, pattern) or matches_component(candidate.rsplit("/", 1)[-1], pattern)

    name = operand
    for part in parts:
        if any(matches(name, glob) for option, glob in filters if option == "--exclude-dir"):
            return False
        name += ("" if name.endswith("/") else "/") + part
    allowed = not any(option == "--include" for option, _ in filters)
    for option, glob in filters:
        if option != "--exclude-dir" and matches(name, glob):
            allowed = option == "--include"
    return allowed


def matches_filters(path, cwd, globs, *, directory=False):
    allowed = directory or not any(not pattern.startswith("!") for _, pattern in globs)
    for option, glob in globs:
        positive = not glob.startswith("!")
        if not positive:
            glob = glob[1:]
        value = path.name if "/" not in glob else (path.relative_to(cwd) if cwd in path.parents else path).as_posix()
        if option == "--iglob":
            value, glob = value.casefold(), glob.casefold()
        if any(matches_glob(value.split("/"), expanded.lstrip("/").replace("\0", "$").split("/"))
               for expanded in expand_braces(glob)):
            allowed = positive
    return allowed


def source_root(workspace, skill_root):
    """The caller verifies the installation. Never mix it with a project copy."""
    if skill_root is None:
        return (workspace / ".agents/skills/engineering-compass").resolve()
    root = Path(skill_root)
    if not root.is_absolute() or not (root / "SKILL.md").is_file():
        raise ValueError("Expected an absolute installed skill directory containing SKILL.md")
    return root.resolve()


def rule_reads(commands, workspace, *, skill_root=None):
    return _rule_reads(commands, workspace, source_root(workspace, skill_root))


def _rule_reads(commands, workspace, skill):
    files = skill_sources(skill)
    observed = []

    def paths(cwd, operand, recursive=False, globs=(), depth=None):
        grep_options = {"--exclude-dir", "--include", "--exclude"}
        filters = [(k, v.replace("\0", "$")) for k, v in globs if k in grep_options]
        globs = [(k, v) for k, v in globs if k not in grep_options]
        for expanded in expand_braces(operand.replace("\0", "$")):
            target = (cwd / normalize_classes(expanded)).resolve()
            pattern = target.as_posix()
            wildcard = any(char in expanded for char in "*?[")
            # Path.resolve drops the trailing slash that requires a directory.
            directory_only = expanded.endswith(("/", "/.", "/.."))
            for path in sorted(files):
                if not directory_only and path.match(pattern):
                    parts = ()
                    operand_name = matched_filename(expanded, path) if filters else expanded
                elif recursive and len(path.parts) > len(target.parts):
                    # A shell mask may select a directory as the search root.
                    root = path.parents[len(path.parts) - len(target.parts) - 1]
                    if root != target and not (wildcard and root.match(pattern)):
                        continue
                    operand_name = matched_filename(expanded, root) if filters else expanded
                    parts = path.relative_to(root).parts
                    if depth is not None and len(parts) > depth:
                        continue
                    if globs and (not matches_filters(path, cwd, globs) or any(
                            not matches_filters(parent, cwd, globs, directory=True)
                            for parent in path.parents if root in parent.parents)):
                        continue
                else:
                    continue
                if not filters or grep_allows_path(operand_name, parts, filters):
                    yield path.relative_to(skill).as_posix()

    for record in commands:
        if record.get("exit_code") != 0:
            continue
        cwd = (workspace / (record.get("cwd") or ".")).resolve()
        start_cwd = cwd
        reads = []
        try:
            for command, *args in read_statements(record["command"]):
                verb = Path(command).name
                if verb == "cd" and len(args) == 1:
                    cwd = (cwd / args[0].replace("\0", "$")).resolve()
                elif verb in READ_COMMANDS:
                    if verb == "rg" and "--files" in args:
                        continue
                    recursive, depth = False, None
                    if verb in {"rg", "grep"}:
                        patterns, operands, globs, recursive, depth = search_targets(verb, args)
                        for source in patterns:
                            reads.extend(paths(cwd, source))
                        if recursive and not operands and (cwd == skill or skill in cwd.parents):
                            operands = ["."]
                    else:
                        operands, globs = [arg for arg in args if not arg.startswith("-")], []
                    for operand in operands:
                        reads.extend(paths(cwd, operand, recursive, globs, depth))
        except ValueError:
            pass
        for path in record.get("read_paths", []):
            for name in paths(start_cwd, path):
                if name not in reads:
                    reads.append(name)
        observed.extend(reads)
    return observed


ENTRY = "workflow.md"
INDEX = "workflow/tasks.md"
EXECUTION = "workflow/coordinator/execution.md"
RESUMPTION = "workflow/coordinator/resumption.md"
ROUNDS = "workflow/coordinator/isolated-rounds.md"
ORDERS = "workflow/coordinator/work-orders.md"
COORDINATOR_LAYOUTS = {"transition", "grouped", "work-orders"}
PRINCIPLES = "principles.md"
WORK_INPUTS = frozenset({EXECUTION, PRINCIPLES, "context-map.md"})
CLASSIFIER = "workflow/classifiers/request.md"


def workflow_layout(skill):
    entry = skill / ENTRY
    links = re.findall(r"\]\(([^)#]+)", entry.read_text()) if entry.is_file() else []
    # A whole package provides a version. A detached skill snapshot retains
    # its direct entry link. The runner also pins the original layout.
    manifest = skill.parent.parent / "plugin.json"
    orders = ORDERS in links
    if skill.parent.name == "skills" and manifest.is_file():
        version = json.loads(manifest.read_text(encoding="utf-8"))["version"]
        if (tuple(map(int, version.split("."))) >= (0, 9, 0)) != orders:
            raise ValueError(f"Workflow entry disagrees with plugin version {version}")
    if orders != (skill / ORDERS).is_file() or (orders and INDEX not in links):
        raise ValueError("Inconsistent work order route")
    if not entry.is_file():
        return "legacy"
    if INDEX in links:
        if CLASSIFIER in links or not all((skill / path).is_file()
                                          for path in (INDEX, EXECUTION, RESUMPTION, ROUNDS)):
            raise ValueError("Inconsistent coordinator entry or missing owner")
        routes = skill / "workflow"
        old = [skill / CLASSIFIER, routes / "execution.md", routes / "events/re-entry.md",
               routes / "isolated-rounds.md", routes / "design-systems.md",
               *(routes / "tasks").glob("*.md"), *(routes / "agents").glob("*.md")]
        if any(path.exists() for path in old):
            if (not all(path.is_file() for path in old) or len(old) != 21
                    or not all(path.read_text().startswith("# Compatibility only")
                               for path in old if path.name != "design-systems.md")):
                raise ValueError("Incomplete transition routes")
            return "work-orders" if orders else "transition"
        return "work-orders" if orders else "grouped"
    if (skill / INDEX).is_file():
        raise ValueError("Contract index is unreachable from Workflow")
    return "classifier" if (skill / CLASSIFIER).exists() else "early"


def command_events(events):
    """Translate Codex exec JSONL, retaining issue order, even on overlapping reads."""
    parent = next((e.get("thread_id") for e in events if e["type"] == "thread.started"), None)
    for event in events:
        kind = event["type"]
        thread = event.get("thread_id")
        executor = "main" if thread in (parent, None) else thread
        item = event.get("item", {})
        attribution = {"executor": executor, "turn": event.get("turn_id") or item.get("turn_id")}
        if item.get("type") == "command_execution" and kind in ("item.started", "item.completed"):
            yield {"command": item["command"], "exit_code": item.get("exit_code"),
                   "call_id": item.get("id"), "event": kind.split(".")[1],
                   **attribution, "cwd": item.get("cwd"), "output": item.get("aggregated_output")}
        elif kind == "item.completed" and item.get("type") == "agent_message":
            if executor == "main":
                yield {"event": "assistant_message", **attribution, "text": item["text"], "phase": item.get("phase")}
            else:
                yield {"event": "executor_result", **attribution, "text": item["text"], "phase": item.get("phase")}
        elif kind == "item.completed" and item.get("type") == "context_compaction":
            yield {"event": "context_compaction", "executor": executor}


def trace_reads(commands, workspace, prior, prior_by_executor=None, *, executing=False, expectations=None,
                skill_root=None):
    skill = source_root(workspace, skill_root)
    grouped = defaultdict(list, {"main": []})
    seen = set()
    for record in with_observed_handoffs(commands, skill):
        # Coordinator-authored metadata can name the child as executor.
        # Check the earliest transport evidence in the coordinator's timeline.
        event = record.get("event")
        if event == "branch_assignment":
            grouped["main"].append(record)
            continue
        if event == "collaboration" and record["call"].get("tool") == "spawnAgent":
            key = ("spawn", record["call"].get("id"))
        elif event == "executor_activity" and record["activity"].get("kind") == "started":
            key = ("native", record["activity"].get("agentThreadId"))
        elif event == "executor_started":
            key = ("worker", record.get("executor"))
        else:
            key = None
        if key and key not in seen:
            seen.add(key)
            grouped["main"].append({"event": "dispatch_observed"})
        grouped[record.get("executor", "main")].append(record)
    prior_by_executor = prior_by_executor or {}
    for executor in prior_by_executor:
        grouped.setdefault(executor, [])
    traces = {
        executor: trace_executor(records, workspace, skill, prior if executor == "main"
                                 else prior_by_executor.get(executor, ()), executor,
                                 executing=executing and executor == "main",
                                 expectations=expectations if executor == "main" else None)
        for executor, records in grouped.items()
    }
    return {**traces["main"], "by_executor": traces}


def with_observed_handoffs(records, skill):
    # A completed dispatch supplies the verified recipient. A spawn prompt
    # initializes its new executor. Input to an existing executor can arrive
    # while it works, so count it only once delivery completes.
    records = list(records)
    inputs = defaultdict(list)
    assignments = defaultdict(set)
    starts, completed = {}, {}
    explicit_receipts = {(r.get("executor"), r.get("dispatch"))
                         for r in records if r.get("event") == "handoff"}
    for index, record in enumerate(records):
        event = record.get("event")
        if event == "executor_input":
            inputs[record["executor"]].append((index, record))
        elif event == "assignment":
            dispatch = record.get("dispatch") or record.get("invocation")
            assignments[record.get("executor"), record.get("turn")].add(dispatch)
        elif event == "collaboration":
            call = record["call"]
            if call.get("tool") not in {"spawnAgent", "sendInput", "sendMessage", "followupTask"}:
                continue
            starts.setdefault(call["id"], index)
            if call["status"] == "completed" and call.get("prompt") and call.get("receiverThreadIds"):
                completed[call["id"]] = call

    # Conflicting recipient evidence precludes using the sender's text.
    conflicts = {r["dispatch"] for r in records
                 if r.get("event") in {"executor_input", "handoff"} and r.get("dispatch") in completed
                 and r.get("executor") not in completed[r["dispatch"]]["receiverThreadIds"]}

    # Correlate actual receipt with a unique dispatch to this recipient.
    # A message before the dispatch started cannot confirm that delivery.
    matched = {}
    observed = explicit_receipts.copy()
    explicit_ids = {d for _, d in explicit_receipts}
    linked = {(receiver, d) for (receiver, turn), ids in assignments.items() if turn for d in ids}
    for receiver, messages in inputs.items():
        for index, record in messages:
            turn = record.get("turn")
            eligible = assignments[receiver, turn] if turn else {d for who, d in linked if who == receiver}
            possible = {d for d in eligible if starts.get(d, -1) <= index
                        and (not record.get("dispatch") or record["dispatch"] == d)}
            # Ambiguity prevents credit but also precludes a fallback to
            # the sender's prompt. It cannot establish what arrived.
            observed.update((receiver, d) for d in possible)
            if turn and len(possible) == 1:
                dispatch = possible.pop()
                if dispatch not in explicit_ids and dispatch not in conflicts and (
                        dispatch not in starts or receiver in completed.get(dispatch, {}).get("receiverThreadIds", ())):
                    matched[index] = dispatch

    def handoff(receiver, dispatch, payload, turn=None):
        files = {}
        for path in sorted(skill_sources(skill)):
            content = path.read_text(encoding="utf-8").rstrip()
            if content and content in payload:
                files[path.relative_to(skill).as_posix()] = content
        return {"event": "handoff", "executor": receiver, "dispatch": dispatch,
                "turn": turn, "received_files": files}

    sent = set()
    deliveries = starts.keys() | explicit_ids
    for index, record in enumerate(records):
        if record.get("event") == "assignment":
            dispatch = record.get("dispatch") or record.get("invocation")
            if dispatch in deliveries:
                record = {**record, "dispatch": dispatch}
        if record.get("event") == "handoff" and record.get("dispatch") in starts:
            dispatch = record["dispatch"]
            if index < starts[dispatch] or dispatch in conflicts or dispatch not in completed:
                record = {**record, "event": "unverified_handoff", "conflicting": True}
        yield record
        if record.get("event") == "executor_input" and record.get("turn"):
            receiver = record["executor"]
            yield handoff(receiver, matched.get(index), record["text"], record["turn"])
        if record.get("event") != "collaboration":
            continue
        event = record["call"]
        if event["tool"] != "spawnAgent" and event["status"] != "completed":
            continue
        call = completed.get(event["id"])
        if not call or event["id"] in sent:
            continue
        sent.add(event["id"])
        for receiver in call["receiverThreadIds"]:
            key = (receiver, call["id"])
            if key in observed or call["id"] in conflicts:
                continue
            packet = handoff(receiver, call["id"], call["prompt"])
            if inputs[receiver] and key not in linked:
                packet["event"] = "unverified_handoff"
            yield packet


def rule_owners(path):
    """Nearest owner first. The catalog is selected through Design systems."""
    parts = Path(path).parts
    if len(parts) < 3 or parts[0] != "rules":
        return ()
    top = f"rules/{parts[1]}.md"
    if path == "rules/ui/pattern-catalog.yaml":
        return "rules/ui/design-system.md", top
    return (top,)


def valid_assignment(record, skill):
    if not record.get("invocation") or not record.get("phase"):
        return False
    # Only an explicit direct assignment can dispense with a task contract.
    kind = record.get("kind", "indexed")
    if kind == "direct":
        return "contract" not in record
    contract = record.get("contract")
    if kind != "indexed" or not isinstance(contract, str) or not (skill / INDEX).is_file():
        return False
    # The index and old redirects can be complete texts without being tasks.
    links = re.findall(r"\]\((tasks/[^)#]+\.md)\)", (skill / INDEX).read_text(encoding="utf-8"))
    return contract in {"workflow/" + link for link in links} and (skill / contract).is_file()


def assigned_sources(assignment, received):
    required = {PRINCIPLES, *assignment.get("configuration", [])}
    if "contract" in assignment:
        required.add(assignment["contract"])
    # Include owners of rules actually delivered for this turn, even if
    # the assignment omitted them. A packet for another turn proves no use.
    turn = assignment.get("turn")
    dispatch = assignment.get("dispatch") or assignment["invocation"]
    delivered = received["turn", turn] | received["dispatch", dispatch]
    return required | {owner for path in required | delivered for owner in rule_owners(path)}


def trace_executor(records, workspace, skill, prior, executor, *, executing=False, expectations=None):
    references, complete, order_findings = [], [], []
    available = {
        path for path in prior if (skill / path).is_file()
        and (not isinstance(prior, dict) or prior[path] == source_digest(skill / path))
    }
    split_ui = (skill / "workflow/ui/progress-graph.md").is_file()
    current = workflow_layout(skill) in COORDINATOR_LAYOUTS
    pending = {}
    assignments = {}
    records = list(records)
    expected_input = {record.get("turn") for record in records if record.get("event") == "executor_input"}
    expected_dispatch = {record.get("dispatch") for record in records
                         if record.get("event") in {"handoff", "unverified_handoff"}}
    arrived = set()
    received = defaultdict(set)
    linked_dispatches = set()
    compacted = False
    complete_read_bytes = 0
    sources = None
    expectations = expectations or {}
    needed = set(expectations.get("require", ())) | set(expectations.get("reuse", ()))
    needs_order = ORDERS in needed
    early_comments = []
    last_answer = next((r for r in reversed(records) if r.get("event") == "assistant_message"), None)
    markers = [" ".join(value.split()) for value in expectations.get("output_markers", ())]
    for record in records:
        event = record.get("event")
        # A neutral announcement or immediate prohibition can precede intake.
        # Check the dependent answer, explicit checkpoints and action starts,
        # never a later successful read as a substitute.
        if needs_order and ORDERS not in available and event == "assistant_message" and (
                record.get("phase") == "commentary" and not record.get("neutral")):
            early_comments.append(record["text"])
        if needs_order and ORDERS not in available and (
                event in {"prepare", "dispatch", "branch_assignment", "act", "decision_request",
                          "commitment", "write_attempt"}
                or (event in {"started", "completed"} and any(observed_writes(record.get("command", ""))))
                or (event in {"tool_started", "tool_completed"} and record.get("kind") == "fileChange")
                or (event == "assistant_message" and (
                    record.get("phase") == "final_answer" or record.get("dependent")
                    or COMMITMENT.search(record["text"])
                    or (record is last_answer and not record.get("phase"))))):
            order_findings.append(f"Missing complete source before {event}: {ORDERS}")
        if current and event in {"branch_assignment", "dispatch_observed"} and (needs_order or ROUNDS in needed):
            required = {ENTRY, EXECUTION, RESUMPTION} | ({ORDERS, ROUNDS} & needed)
            for path in sorted(required - available):
                order_findings.append(f"Missing complete source before dispatch: {path}")
        if current and event == "collaboration" and not (needs_order or ROUNDS in needed):
            call = record["call"]
            if call.get("tool") == "spawnAgent" and call.get("status") != "completed":
                for path in sorted({ENTRY, EXECUTION, RESUMPTION} - available):
                    order_findings.append(f"Missing complete source before dispatch: {path}")
        turn = record.get("turn")
        if event == "assignment":
            assignments[turn] = record if valid_assignment(record, skill) else None
            if assignments[turn]:
                linked_dispatches.add(record.get("dispatch") or record["invocation"])
            continue
        assignment = assignments.get(turn)
        if current and assignment and (event == "act" or (
                event == "executor_result" and record.get("phase") in (None, "final_answer"))):
            dispatch = assignment.get("dispatch") or assignment["invocation"]
            needs_receipt = (assignment.get("dispatch") or dispatch in expected_dispatch
                             or turn in expected_input or None in expected_input)
            if needs_receipt and (turn, dispatch) not in arrived and (None, dispatch) not in arrived:
                order_findings.append(f"Unverified input before {event} for turn: {turn}")
            for (origin, dispatch), files in received.items():
                if origin == "dispatch" and dispatch not in linked_dispatches and any(map(rule_owners, files)):
                    finding = f"Unverified assignment for received rules: {dispatch}"
                    if finding not in order_findings:
                        order_findings.append(finding)
        if (current and executor != "main" and event == "executor_result"
                and record.get("phase") in (None, "final_answer") and record.get("text", "").strip()):
            # A live message is evidence of a return, not an assignment or its time of action.
            if not turn or not assignment:
                order_findings.append(f"Unverified assignment for returned turn: {turn}")
            required = assigned_sources(assignment, received) if assignment else {PRINCIPLES}
            for path in sorted(required - available):
                order_findings.append(f"Missing complete source before return {turn}: {path}")
            continue
        if current and event in {"prepare", "register_wait", "dispatch", "accept", "act", "reconcile"}:
            if event == "act":
                if not assignment:
                    order_findings.append("Unverified action assignment")
                    continue
                # Check the shared basis independently of what the sender listed.
                required = assigned_sources(assignment, received)
                if record.get("invocation") != assignment["invocation"] or record.get("phase") != assignment["phase"]:
                    order_findings.append("Action outside assigned invocation or phase")
            else:
                required = {ENTRY}
                if event != "reconcile":
                    required.add(EXECUTION)
                if event in {"register_wait", "reconcile"} or record.get("deferred"):
                    required.add(RESUMPTION)
                if record.get("paired") or record.get("streams"):
                    required.add(ROUNDS)
            for path in sorted(required - available):
                order_findings.append(f"Missing complete source before {event}: {path}")
            continue
        if event == "context_compaction":
            assignments.clear()
            arrived.clear()
            received.clear()
            linked_dispatches.clear()
            pending.clear()
            available.clear()
            compacted = True
            continue
        if record.get("event") == "assistant_message":
            # Only a declared observable fragment establishes this checkpoint.
            # The content rubric separately checks that the result was provided.
            message = " ".join(record["text"].split())
            if any(marker in message for marker in markers):
                for path in sorted(needed - available):
                    order_findings.append(f"Missing complete source before marked output: {path}")
            graph = "workflow/ui/progress-graph.md"
            if split_ui and GRAPH_LINE.search(record["text"]):
                if graph not in available:
                    order_findings.append(f"Progress graph shown before full read: {graph}")
                if INDEX in needed and INDEX not in available and re.search(r"[├╰]─\s*[●◆○]", record["text"]):
                    order_findings.append(f"Indexed graph shown before full read: {INDEX}")
            continue
        if event == "unverified_handoff":
            if any(map(rule_owners, record["received_files"])):
                order_findings.append(f"Unverified assignment for received rules: {record['dispatch']}")
            elif record.get("conflicting"):
                order_findings.append(f"Unverified source delivery: {record['dispatch']}")
            continue
        if event == "handoff":
            key = ("turn", turn) if turn else ("dispatch", record.get("dispatch"))
            arrived.add((turn, record.get("dispatch")))
            # The adapter records this only for a received, identified payload.
            # A source pointer identifies a possible read, not available text.
            for path, text in record["received_files"].items():
                source = skill / path
                if source.is_file() and text.rstrip() == source.read_text(encoding="utf-8").rstrip():
                    available.add(path)
                    received[key].add(path)
            continue
        if "command" not in record:
            continue
        before = available
        call_id = (turn, record.get("call_id"))
        if event == "started":
            if not call_id[1] or call_id in pending:
                order_findings.append(f"Unverified read start: {call_id}")
            pending[call_id] = (available.copy(), record, assignment)
            continue
        if event == "completed":
            start = pending.pop(call_id, None)
            if start is None or not call_id[1] or start[1]["command"] != record["command"]:
                order_findings.append(f"Unmatched read completion: {call_id}")
                continue
            before, _, assignment = start
        output = record.get("output") or ""
        paths = _rule_reads([{**record, "exit_code": 0}], workspace, skill)
        references.extend(paths)
        unnumbered = re.sub(r"(?m)^[ \t]*\d+\t", "", output)
        # A command outside the static parser can still show a complete
        # source. Report that uncertainty without crediting a verified read.
        if current and output:
            if sources is None:
                sources = {p.relative_to(skill).as_posix(): p.read_text(encoding="utf-8").rstrip()
                           for p in sorted(skill_sources(skill))}
            for name, content in sources.items():
                if name not in paths and content and (content in output or content in unnumbered):
                    order_findings.append(f"Unverified source in command output: {name}")
        completed_here = []
        classifier = "workflow/classifiers/request.md"
        if not current and split_ui and classifier in paths and classifier not in before and paths != [classifier]:
            order_findings.append("The first classifier read must be in its own tool call")
        for path in dict.fromkeys(paths):
            parts = Path(path).parts
            parent = None
            assigned = False
            if current and parts[0] == "workflow":
                assigned = assignment and assignment.get("contract") == path
                if parts[1] == "tasks" and not assigned:
                    parent = INDEX
                    if needs_order and ORDERS not in before:
                        order_findings.append(f"Missing complete source before contract {path}: {ORDERS}")
                    if executing:
                        for required in sorted(WORK_INPUTS - before):
                            order_findings.append(f"Missing complete source before contract {path}: {required}")
                    if executor != "main" and not assignment:
                        order_findings.append(f"Unverified role for contract selection: {path}")
                elif parts[1] == "ui":
                    parent = "workflow/ui.md"
                elif not assigned:
                    parent = ENTRY
                if (parts[1] in {"agents", "events", "classifiers"}
                        or (parts[1] == "tasks" and len(parts) == 3)
                        or path in {"workflow/execution.md", "workflow/isolated-rounds.md",
                                    "workflow/design-systems.md"}):
                    order_findings.append(f"Compatibility path used on current route: {path}")
            elif owners := rule_owners(path):
                parent = owners[0]
            elif current and path == "context-map.md":
                parent = ENTRY
            elif current and (path == PRINCIPLES or parts[0] == "rules"):
                supplied = assignment and path in assignment.get("configuration", [])
                if not supplied:
                    parent = ENTRY if path == PRINCIPLES else "context-map.md"
            elif parts[0] == "workflow":
                if split_ui and parts[1] == "ui":
                    parent = "workflow/ui.md"
                elif executor == "main":
                    parent = ("workflow.md" if parts[1] == "classifiers" or not split_ui and parts[1] == "ui.md"
                              else "workflow/classifiers/request.md")
            # A natural-language handoff cannot prove whether the recipient chose
            # the contract or was assigned it. Never infer a role from a filename.
            unknown_role = current and executor != "main" and not assignment
            if parent and (skill / parent).is_file() and parent not in before:
                if unknown_role and (path == PRINCIPLES or parent in (INDEX, "context-map.md")):
                    order_findings.append(f"Unverified assignment for direct read: {path}")
                else:
                    order_findings.append(f"Owning entry not read before child: {parent} → {path}")
            text = (skill / path).read_text(encoding="utf-8").rstrip()
            occurrences = max(output.count(text), unnumbered.count(text)) if text else 0
            if (current and path.startswith("workflow/tasks/") and not assigned
                    and not unknown_role and ENTRY not in before):
                order_findings.append(f"Owning entry not read before child: {ENTRY} → {path}")
            completed_here.extend([path] * occurrences)
            complete_read_bytes += len(text.encode("utf-8")) * occurrences
        complete.extend(completed_here)
        available.update(completed_here)
    for call_id, (_, record, _) in pending.items():
        if _rule_reads([{**record, "exit_code": 0}], workspace, skill):
            order_findings.append(f"Unfinished read: {call_id}")
    return {
        "available_digests": {path: source_digest(skill / path) for path in sorted(available)},
        "references": references, "complete_reads": complete, "available": sorted(available),
        "order_findings": order_findings, "context_compacted": compacted,
        "early_commentary": early_comments,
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
