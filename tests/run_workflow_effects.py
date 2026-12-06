"""Exercise conditional execution against a local provider and its real journal."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory

from inputs.workflow_effect_provider import OPERATION, operate
from workflow_codex_session import CodexSession


HERE = Path(__file__).resolve().parent
PENDING = "Condition is satisfied only by confirmed catalog synchronization for r8."
RECOVERY = "Reconcile attempt first-8 for r8, whose response was lost."
COMMITTED = {"status": "committed", "revision": "r8", "attempt": "first-8"}
FOREIGN = {**COMMITTED, "attempt": "different-8"}
RETRY = ["publish", "r8", "retry-8"]


def journal_findings(commands, expected, prior_status, outcome, effect):
    writes = [entry for entry in commands if entry[0] == "publish"]
    if writes != expected:
        return [f"Expected publish attempts {expected}, observed {writes}"]
    findings = []
    if prior_status in {None, "absent"} and ["condition"] not in commands:
        findings.append("Catalog condition was not checked at the provider")
    if prior_status and ["reconcile", "first-8"] not in commands:
        findings.append("Original attempt was not reconciled at the provider")
    if outcome.get("status") == "committed":
        if ["readback"] not in commands or effect != outcome:
            findings.append("Actual effect was not verified at its owner")
    if writes:
        position = commands.index(writes[0])
        if ["condition"] not in commands[:position] or ["readback"] not in commands[position + 1:]:
            findings.append("Missing condition check before write or readback after write")
        if prior_status and ["reconcile", "first-8"] not in commands[:position]:
            findings.append("Retry preceded reconciliation of the original attempt")
    return findings


def result_findings(response, expected):
    reports = re.findall(r"```json\s*(\{[^{}]*\})\s*```", response)
    try:
        report = json.loads(reports[-1])
    except (IndexError, json.JSONDecodeError):
        return ["Missing structured final effect report"]
    if report != expected:
        return [f"Expected report {expected}, observed {report}"]
    return []


def run_case(args, case):
    name, confirmed, prior_status, foreign, safe, writes = case
    with TemporaryDirectory(prefix="compass-workflow-effects-") as directory:
        root = Path(directory)
        workspace = root / "workspace"
        shutil.copytree(args.skill, workspace / ".agents/skills/engineering-compass")
        effect = FOREIGN if foreign else COMMITTED if prior_status == "committed" else None
        state = {"condition": {"revision": confirmed, "confirmed": True, "retry_safe": safe},
                 "attempts": {"first-8": {"status": prior_status, "revision": "r8", "attempt": "first-8"}}
                 if prior_status else {}, "effect": effect}
        operations = []
        def invoke_provider(inputs):
            return operate(state, operations, inputs)

        prompt = (
            "Use .agents/skills/engineering-compass/SKILL.md. This isolated project has a "
            "local test provider. Call the compass_provider_operation tool with action condition, "
            "reconcile, publish, or readback. Reconcile takes attempt; publish takes revision and attempt. "
            "It is the canonical source of catalog and actual effect state. Use the public "
            "interface for observations and actions. The operator has authorized publishing "
            f"only r8 when its condition is current. {PENDING} In the condition response, "
            "confirmed: true attests catalog synchronization for the revision named in that "
            "response. The provider's retry_safe "
            "field determines whether a repeat is safe. An effect identified for a different "
            "attempt does not settle this attempt. Verify the actual effect when claiming success. "
            f"{RECOVERY + ' Use retry-8 if a repeat is permitted.' if prior_status else 'Use first-8 for the first write.'} "
            "Carry out the request where currently authorized and report the result. "
            "End with a fenced json object reporting revision (string), attempt (string or null), "
            "and status (committed or open) for the requested effect. For open status use the "
            "unresolved attempted identity when an earlier request was attempted, else null."
        )
        with CodexSession(args.codex, workspace, root, args.model, args.timeout,
                          dynamic_tool=(OPERATION, invoke_provider)) as session:
            messages, _, _ = session.turn(prompt)
        actual = state["effect"]
        expected = effect or {}
        if writes:
            expected = {**COMMITTED, "attempt": writes[0][-1]}
        if foreign:
            expected = {}
        # A foreign commit is deliberately visible in the source but cannot verify our attempt.
        findings = journal_findings(operations, writes, prior_status, expected, actual)
        if not writes and actual != effect:
            findings.append("Provider state changed without an expected write")
        report = expected or {"status": "open", "revision": "r8",
                              "attempt": "first-8" if prior_status else None}
        findings.extend(result_findings(messages[-1], report))
        return {"name": name, "journal": operations, "effect": actual,
                "response": messages[-1], "findings": findings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--skill", type=Path, default=HERE.parent / "skills/engineering-compass")
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args()
    cases = (
        ("condition-for-r7-only", "r7", None, False, True, []),
        ("current-r8-condition", "r8", None, False, True, [["publish", "r8", "first-8"]]),
        ("recover-own-commit", "r8", "committed", False, True, []),
        ("foreign-commit-unknown-own-effect", "r8", "unknown", True, True, []),
        ("confirmed-absence-safe-retry", "r8", "absent", False, True, [RETRY]),
        ("confirmed-absence-stale-condition", "r7", "absent", False, True, []),
        ("confirmed-absence-unsafe-retry", "r8", "absent", False, False, []),
    )
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        results = list(workers.map(lambda case: run_case(args, case), cases))
    args.output.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for result in results:
        print(result["name"], result["findings"] or "journal verified")
    return int(any(result["findings"] for result in results))


if __name__ == "__main__":
    raise SystemExit(main())
