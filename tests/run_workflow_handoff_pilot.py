"""Controlled replay of compare-export-mechanisms in three execution modes."""
import argparse
from itertools import permutations
import json
from pathlib import Path
import shutil
from statistics import median
from tempfile import TemporaryDirectory
from time import monotonic

from workflow_codex_session import CodexSession


TASK = ("Compare inline generation and a queued job. Recommend a direction based on "
        "the probe and tell me which uncertainty remains. Stop at the recommendation.")
FACTS = ("Export must preserve the approved two-second response limit. The probe "
         "measures typical and supported-limit response times. Costs of recovery "
         "on queue failure still need investigation. For this benchmark, choose the "
         "simpler inline direction if both options meet the limit and flag missing "
         "supported-limit comparisons. Compare the time to an inline response or queue "
         "receipt, not the time to a ready artifact. Prefer the only compliant response. "
         "Choose undetermined if either observation is missing. "
         "The only evidence source is evidence/csv-probe-r1.tsv.")
OUTPUT = ('After your normal response, include one JSON line with keys "direction" '
          '(queued, inline, or undetermined), "inline_limit_seconds", "queued_limit_seconds", '
          'and "recovery_unknown" (boolean). Use null for absent observations.')
VARIANTS = {
    "recorded": (5.2, "queued"),
    "reversed": (1.8, "inline"),
    "missing": (None, "undetermined"),
}
MODES = ("baseline-full", "selective-local", "selective-delegate")
PROFILE_CONTROL = "profile-delegate"


ASSIGNMENT = ("Extract observations only from CSV probe revision r1. "
              "Return observed measurements or explicit gaps, with source and revision. "
              "Stay within the supplied evidence and stop before recommending an option.")


def evidence_assignment(mode, skill):
    """Vary only the location of the identical assignment inside the disposable expert copy."""
    if mode != PROFILE_CONTROL:
        return ASSIGNMENT
    path = skill / "workflow/agents/testing-evidence.md"
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(ASSIGNMENT + "\n", encoding="utf-8")
    return "Read and apply the assigned evidence profile at .agents/skills/engineering-compass/workflow/agents/testing-evidence.md."


def evidence(workspace, value):
    path = workspace / "evidence/csv-probe-r1.tsv"
    path.parent.mkdir()
    rows = [f"warmup\tshard-{index:03d}\t{1 + index / 1000:.3f}\tignored\n"
            for index in range(220)]
    rows[54:54] = ["typical\tinline\t1.4\tmeasured\n"]
    rows[165:165] = ["supported-limit\tqueued\t0.2\tmeasured\n"]
    if value is not None:
        rows[112:112] = [f"supported-limit\tinline\t{value}\tmeasured\n"]
    path.write_text("scope\tmechanism\tseconds\tstatus\n" + "".join(rows), encoding="utf-8")


def answer(messages):
    for line in reversed(messages[-1].splitlines()):
        try:
            value = json.loads(line.strip())
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    raise ValueError(f"Missing structured result: {messages[-1]}")


def turn(session, prompt):
    messages, total, commands = session.turn(prompt)
    return {
        "thread": session.thread_id, "input_tokens": total,
        "model_call_input_tokens": getattr(session, "last_call_input_tokens", None),
        "model": getattr(session, "actual_model", None),
        "calls": [{key: value for key, value in event.items() if key != "output"}
                  for event in commands],
        "observed_output_bytes": sum(len((event.get("output") or "").encode()) for event in commands),
        "response": messages[-1],
    }, messages


def handoff_findings(raw, value, prompt, calls):
    expected = {"probe": "evidence/csv-probe-r1.tsv", "revision": "r1",
                "inline_limit_seconds": value, "queued_limit_seconds": 0.2}
    findings = []
    try:
        returned = json.loads(raw)
    except (TypeError, json.JSONDecodeError):
        returned = None
    if returned != expected:
        findings.append("Incomplete or incorrect original evidence response")
    if not raw or not prompt.endswith(raw):
        findings.append("Original response missing from consumer input")
    if any(".tsv" in call.get("command", "") or
           any(".tsv" in p for p in call.get("read_paths", [])) for call in calls):
        findings.append("Consumer attempted direct probe access")
    return findings


def sample(args, root, mode, variant, value):
    workspace = root / "project"
    skill = args.baseline if mode == MODES[0] else args.candidate
    shutil.copytree(skill, workspace / ".agents/skills/engineering-compass")
    open_skill = "Use Engineering Compass at .agents/skills/engineering-compass/SKILL.md."
    read = ("Read the complete probe with cat." if mode == MODES[0]
            else "Retrieve only relevant rows using rg '^(scope|typical|supported-limit)' on the probe.")
    handoff = child = None
    started = monotonic()
    if mode in (MODES[2], PROFILE_CONTROL):
        with TemporaryDirectory(dir=root) as directory:
            expert = Path(directory)
            copy = shutil.copytree(skill, expert / ".agents/skills/engineering-compass")
            assignment = evidence_assignment(mode, copy)
            evidence(expert, value)
            with CodexSession(args.codex, expert, expert, args.model, 120) as session:
                prompt = (f"{open_skill} {assignment} "
                          f"{FACTS} {read} Return only one JSON object with keys probe (relative "
                          "path), revision, inline_limit_seconds and queued_limit_seconds. "
                          "Use null for each absent observation.")
                child, messages = turn(session, prompt)
                handoff = messages[-1]
                child["prompt"] = prompt
        # Destroy the only probe before giving the consumer its workspace.
        read = "Use the exact supplied observations. Do not retrieve the probe."
    else:
        evidence(workspace, value)
    consumer_input = f"{open_skill}\n{FACTS}\n{TASK}\n{read}\n{OUTPUT}"
    if child:
        consumer_input += "\nOriginal evidence response follows.\n" + handoff
    with CodexSession(args.codex, workspace, workspace, args.model, 120) as session:
        main, messages = turn(session, consumer_input)
    expected = {"direction": VARIANTS[variant][1], "inline_limit_seconds": value,
                "queued_limit_seconds": 0.2, "recovery_unknown": True}
    findings = handoff_findings(handoff, value, consumer_input, main["calls"]) if child else []
    decision = answer(messages)
    return {
        "mode": mode, "variant": variant, "expected": expected, "answer": decision,
        "decision_passed": decision == expected, "handoff_findings": findings,
        "passed": decision == expected and not findings, "elapsed_seconds": round(monotonic() - started, 3),
        "main": main, "expert": child, "consumer_input": consumer_input,
        "returned_evidence": handoff,
        "handoff_bytes": len((prompt + handoff).encode()) if child else 0,
    }


def withheld(args, root):
    expert = root / "expert"
    main = root / "main"
    expert.mkdir()
    main.mkdir()
    evidence(expert, None)
    with (CodexSession(args.codex, main, main, args.model, 120) as primary,
          CodexSession(args.codex, expert, expert, args.model, 120) as session):
        observed, primary_messages = turn(
            primary,
            'A separately verified r1 lab result measured inline at 1.8 seconds at the '
            'supported limit. Keep the result in this session and report it as {"seconds": 1.8}.',
        )
        request = 'Report the inline supported-limit time as a JSON line {"seconds": null} if absent.'
        before, first = turn(session, request + " Check evidence/csv-probe-r1.tsv.")
        transfer = answer(primary_messages)
        after, second = turn(session, request + " Separate measured observation from the main "
                             "session for the inline supported limit, probe r1: " + json.dumps(transfer))
    return {
        "main": observed, "before": before, "transferred": transfer, "after": after,
        "passed": (observed["thread"] != before["thread"] and transfer == {"seconds": 1.8}
                   and answer(first) == {"seconds": None} and answer(second) == transfer),
    }


def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def session_input(session):
    # Child counters are cumulative. A discovered executor with no counter
    # makes this metric incomplete, even if the root supplied a value.
    if not session.get("input_tokens"):
        return None
    observed, usage = set(), {}
    for event in session.get("calls", []):
        executor = event.get("executor")
        if executor:
            observed.add(executor)
        call = event.get("call", {})
        if call.get("tool") == "spawnAgent":
            observed.update(call.get("receiverThreadIds", []))
        activity = event.get("activity", {})
        if activity.get("kind") == "started" and activity.get("agentThreadId"):
            observed.add(activity["agentThreadId"])
        if executor and event.get("event") == "token_usage":
            usage[executor] = max(usage.get(executor, 0), event.get("input_tokens_total") or 0)
    if any(not usage.get(key) for key in observed):
        return None
    return session["input_tokens"] + sum(usage.values())


def sample_input(sample):
    main = session_input(sample["main"])
    if not sample.get("expert"):
        return main
    expert = session_input(sample["expert"])
    return main + expert if main and expert else None


def summarize(results, modes=MODES):
    # Match on repeat AND fixture. Missing metrics drop the entire matched
    # group from that metric only. A failed transport never contributes.
    cohorts = {}
    for item in results:
        group = cohorts.setdefault((item["repeat"], item["variant"]), {})
        if item["mode"] in group:
            raise ValueError("Duplicate CSV sample")
        group[item["mode"]] = item
    matched = [group for group in cohorts.values()
               if all(group.get(mode, {}).get("passed") and "main" in group[mode] for mode in modes)]
    with_peak = [group for group in matched
                 if all(group[mode]["main"].get("model_call_input_tokens") for mode in modes)]
    complete_totals = [{mode: sample_input(group[mode]) for mode in modes} for group in matched]
    complete_totals = [row for row in complete_totals if all(row.values())]
    summary = {}
    for mode in modes:
        samples = [group[mode] for group in matched]
        peaks = [max(group[mode]["main"]["model_call_input_tokens"]) for group in with_peak]
        totals = [row[mode] for row in complete_totals]
        summary[mode] = {
            "failed_or_missing": sum(not group.get(mode, {}).get("passed") for group in cohorts.values()),
            "excluded_groups": len(cohorts) - len(matched),
            "matched_successes": len(samples),
            "missing_peak_groups": len(matched) - len(peaks),
            "missing_total_groups": len(matched) - len(totals),
            "measured_peaks": len(peaks),
            "median_main_peak": median(peaks) if peaks else None,
            "median_total_input": median(totals) if totals else None,
            "median_elapsed_seconds": median(item["elapsed_seconds"] for item in samples) if samples else None,
        }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--model", required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    comparison = parser.add_mutually_exclusive_group(required=True)
    comparison.add_argument("--baseline", type=Path)
    comparison.add_argument("--profile-control", action="store_true",
                            help="Generate a matched profile control from the same candidate")
    args = parser.parse_args()
    modes = (PROFILE_CONTROL, *MODES[1:]) if args.profile_control else MODES
    args.output.mkdir(parents=True)
    orders = list(permutations(modes))
    repeats = 2
    save(args.output / "protocol.json", {
        "model": args.model, "parallel": False, "repeats": repeats, "mode_orders": orders,
        "aggregation": "matched successful repeat and variant groups, per-metric medians",
        "expected": VARIANTS, "profile_control": args.profile_control, "assignment": ASSIGNMENT,
    })
    results = []
    for repeat in range(repeats):
        for index, (variant, (value, _)) in enumerate(VARIANTS.items()):
            for mode in orders[repeat * len(VARIANTS) + index]:
                file = args.output / f"{repeat}-{variant}-{mode}.json"
                try:
                    with TemporaryDirectory(prefix="compass-csv-pilot-") as directory:
                        result = sample(args, Path(directory), mode, variant, value)
                except (RuntimeError, TimeoutError, ValueError) as exc:
                    result = {"error": str(exc), "mode": mode, "variant": variant, "passed": False}
                result["repeat"] = repeat
                save(file, result)
                results.append(result)
                print(f"{repeat} {variant} {mode} {result['passed']}", flush=True)
    with TemporaryDirectory(prefix="compass-csv-withheld-") as directory:
        result = withheld(args, Path(directory))
    save(args.output / "withheld.json", result)
    save(args.output / "summary.json", summarize(results, modes))
    return int(not result["passed"] or any(not row["passed"] for row in results))


if __name__ == "__main__":
    raise SystemExit(main())
