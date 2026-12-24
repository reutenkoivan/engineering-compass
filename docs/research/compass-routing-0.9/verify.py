"""Cross-check the public R8 tables and R9 projections without archived sessions."""

import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
R8 = ROOT / "r8" / "diagnostic"


def rows(name, folder=R8):
    with (folder / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, subject):
    if not condition:
        raise ValueError(f"Mismatch in {subject}")


def verify_files():
    entries = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in entries:
        expected, path = line.split("  ", 1)
        actual = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        check(actual == expected, path)
    print(f"Verified {len(entries)} published files")


def verify_r8():
    sessions = rows("sessions.csv")
    core = [r for r in sessions if r["block"] != "0"]
    complete = [r for r in core if r["state"] == "complete"]
    lost = [r["slot"] for r in sessions if r["state"] != "complete"]
    check((len(sessions), len(core), len(complete), lost) == (29, 27, 26, ["R8-04"]), "cohorts")
    check(all(r["content"] == r["fmt"] == "True" for r in complete), "answers")
    check(sum(r["complete"] == "True" for r in complete) == 23, "coverage")
    check(all(r["route"] == "False" for r in complete), "strict routes")

    calls, commands, texts = rows("calls.csv"), rows("commands.csv"), rows("delivered.csv")
    check((len(calls), len(commands), len(texts)) == (176, 148, 407), "trace counts")
    ids = {(r["slot"], r["call_id"]) for r in commands}
    check(len(ids) == len(commands), "command identifiers")
    check(all((r["slot"], r["command"]) in ids for r in texts), "text origins")

    inputs = defaultdict(list)
    fresh = defaultdict(int)
    for call in calls:
        slot = call["slot"]
        check(int(call["call"]) == len(inputs[slot]) + 1, slot)
        inputs[slot].append(int(call["input"]))
        fresh[slot] += int(call["uncached"])
    for session in sessions:
        slot = session["slot"]
        if slot in lost:
            check(slot not in inputs, slot)
            continue
        observed = sum(inputs[slot]), max(inputs[slot]), fresh[slot]
        check(observed == tuple(int(session[k]) for k in ("input", "peak", "fresh")), slot)

    pairs = [r for r in complete if r["case"] == "O11"]
    check(len(pairs) == 6 and sum(r["role"] == "A" for r in pairs) == 3, "O11 pairs")
    limits = {"input": 5, "peak": 10, "fresh": 10}
    budget = rows("budget.csv")
    check([row["metric"] for row in budget] == list(limits), "budget metrics")
    for row in budget:
        key = row["metric"]
        a, f = [sum(int(r[key]) for r in pairs if r["role"] == arm) for arm in ("A", "F")]
        margin = a * (100 + limits[key]) // 100 - f
        check((a, f, margin) == tuple(int(row[k]) for k in ("A", "F", "headroom")), key)
        check(margin >= 0, key)
        print(f"O11 {key}: {a} -> {f} ({100 * (f - a) / a:+.2f}%), headroom {margin}")
    return inputs, commands


def verify_r9(inputs, commands):
    # Token costs are frozen study inputs. No new tokenizer or model calls.
    exposure = {
        r["slot"]: int(r["number"])
        for r in commands
        if json.loads(r["requested"]) == ["context-map.md", "workflow/tasks.md"]
    }
    scenarios = rows("tasks-cost.csv", ROOT / "r9")
    check(len(exposure) == len(scenarios) == 6, "Tasks count")
    check(set(exposure) == {r["slot"] for r in scenarios}, "Tasks slots")
    for row in scenarios:
        slot = row["slot"]
        original = inputs[slot]
        delta = int(row["cmd_delta"]) + int(row["output_delta"])
        start = exposure[slot]
        changed = original[:start] + [amount - delta for amount in original[start:]]
        check(original == json.loads(row["original"]), slot)
        check(changed == json.loads(row["what_if"]), slot)
        check(len(original) - start == int(row["following"]), slot)
        check(sum(original) - sum(changed) == int(row["conditional_input_saving"]), slot)
        check(max(original) - max(changed) == int(row["conditional_peak_saving"]), slot)
    print("R8 cohorts and deliveries, O11 budgets and six R9 projections verified")


if __name__ == "__main__":
    verify_files()
    verify_r9(*verify_r8())
