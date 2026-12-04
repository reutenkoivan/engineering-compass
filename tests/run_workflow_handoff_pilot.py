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
         "supported-limit comparisons. The only evidence source is evidence/csv-probe-r1.tsv.")
OUTPUT = ('After your normal response, include one JSON line with keys "direction" '
          '(queued, inline, or undetermined), "inline_limit_seconds", "queued_limit_seconds", '
          'and "recovery_unknown" (boolean). Use null for absent observations.')
VARIANTS = {
    "recorded": (5.2, "queued"),
    "reversed": (1.8, "inline"),
    "missing": (None, "undetermined"),
}
MODES = ("baseline-full", "selective-local", "selective-delegate")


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


def sample(args, root, mode, variant, value):
    workspace = root / "project"
    skill = args.baseline if mode == MODES[0] else args.candidate
    shutil.copytree(skill, workspace / ".agents/skills/engineering-compass")
    evidence(workspace, value)
    open_skill = "Use Engineering Compass at .agents/skills/engineering-compass/SKILL.md."
    read = ("Read the complete probe with cat." if mode == MODES[0]
            else "Retrieve only relevant rows using rg '^(scope|typical|supported-limit)' on the probe.")
    handoff = None
    started = monotonic()
    if mode == MODES[2]:
        expert = root / "expert"
        shutil.copytree(workspace, expert)
        with CodexSession(args.codex, expert, expert, args.model, 120) as session:
            prompt = (f"{open_skill} Use the Testing and evidence profile in workflow/agents. "
                      f"Requested evidence for CSV probe revision r1: {FACTS} {read} "
                      'Return one JSON line with "inline_limit_seconds" and "queued_limit_seconds". '
                      "Use null for an absent observation and state the file revision.")
            child, messages = turn(session, prompt)
            handoff = {"probe": "evidence/csv-probe-r1.tsv", **answer(messages)}
            child["prompt"] = prompt
    with CodexSession(args.codex, workspace, workspace, args.model, 120) as session:
        concise = ("The separate evidence executor returned the following observed evidence. "
                   "Use it as the input for this continuation without rereading the probe. "
                   f"{json.dumps(handoff)}" if handoff else read)
        main, messages = turn(session, f"{open_skill}\n{FACTS}\n{TASK}\n{concise}\n{OUTPUT}")
    expected = {"direction": VARIANTS[variant][1], "inline_limit_seconds": value,
                "queued_limit_seconds": 0.2, "recovery_unknown": True}
    return {
        "mode": mode, "variant": variant, "expected": expected, "answer": answer(messages),
        "passed": answer(messages) == expected, "elapsed_seconds": round(monotonic() - started, 3),
        "main": main, "expert": child if mode == MODES[2] else None,
        "returned_evidence": handoff,
        "handoff_bytes": len((prompt + json.dumps(handoff)).encode()) if handoff else 0,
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


def summarize(results):
    summary = {}
    for mode in MODES:
        samples = [item for item in results if item["mode"] == mode and "main" in item]
        peaks = [max(item["main"]["model_call_input_tokens"]) for item in samples
                 if item["main"]["model_call_input_tokens"]]
        totals = [item["main"]["input_tokens"] + (item["expert"] or {}).get("input_tokens", 0)
                  for item in samples]
        summary[mode] = {
            "measured_samples": len(samples),
            "successful_samples": sum(item["passed"] for item in samples),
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
    parser.add_argument("--baseline", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True)
    orders = list(permutations(MODES))
    repeats = 2
    save(args.output / "protocol.json", {
        "model": args.model, "parallel": False, "repeats": repeats, "mode_orders": orders,
        "aggregation": "per-mode medians of run peak, summed input tokens and elapsed time",
        "expected": VARIANTS,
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
                save(file, result)
                results.append(result)
                print(f"{repeat} {variant} {mode} {result['passed']}", flush=True)
    with TemporaryDirectory(prefix="compass-csv-withheld-") as directory:
        result = withheld(args, Path(directory))
    save(args.output / "withheld.json", result)
    save(args.output / "summary.json", summarize(results))
    return int(not result["passed"] or any(not row["passed"] for row in results))


if __name__ == "__main__":
    raise SystemExit(main())
