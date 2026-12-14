"""Compare a graph with a separately established state, never infer events from it."""

import re


def check_graph(graph, index_text, expected):
    """Check one expanded stage. Callers must supply the executor's actual index."""
    labels = set(re.findall(r"^- \[([^\]]+)\]\(tasks/", index_text, re.M))
    issues = []
    heads = [line for line in graph.splitlines() if "(HEAD)" in line]
    if graph.count("(HEAD)") != 1 or expected["focus"] not in heads[0]:
        issues.append("missing, duplicated or misplaced focus")
    rows = re.split(r"^\s*[│ ]*[├╰]─\s*", graph, flags=re.M)[1:]
    if len(rows) != len(expected["tasks"]):
        issues.append("unexpected or missing invocation")
    bindings = expected.get("invocations")
    for position, (row, (glyph, title, context)) in enumerate(zip(rows, expected["tasks"])):
        line, _, detail = row.partition("\n")
        if title not in labels or line.strip() != f"{glyph} {title}".strip():
            issues.append(f"wrong label or state for {title}")
        if context not in detail:
            issues.append(f"wrong subject, result or condition for {title}")
        if not bindings:
            continue
        _, subject, status = bindings[position]
        if subject and subject not in detail:
            issues.append(f"wrong subject for {title}")
        if ("[Paused]" in detail) != (status == "waiting"):
            issues.append(f"incorrect pause for {title}")
        if status == "waiting" and "Awaiting" not in detail:
            issues.append(f"missing wait event for {title}")
        if "(HEAD)" in row and (expected["focus"] not in row or status in {"planned", "completed"}):
            issues.append(f"wrong focus for {title}")
        if status in {"unknown", "pending", "failed", "cancelled"} and not context:
            issues.append(f"missing explicit {status} state for {title}")
    for phrase in expected.get("required", []):
        if phrase not in graph:
            issues.append(f"missing {phrase}")
    for phrase in expected.get("forbidden", []):
        if phrase in graph:
            issues.append(f"unexpected {phrase}")
    if bindings and not any("(HEAD)" in row for row in rows):
        issues.append("focus outside expanded tasks")
    return issues
