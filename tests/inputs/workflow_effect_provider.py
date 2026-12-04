"""Local provider fixture. Every attempted operation is journaled before execution."""

import json
from pathlib import Path
import sys


def main():
    action, *operands = sys.argv[1:]
    state_path = Path(".provider-state.json")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    with Path(".provider-journal.jsonl").open("a", encoding="utf-8") as journal:
        journal.write(json.dumps([action, *operands]) + "\n")
    if action == "condition":
        result = state["condition"]
    elif action == "reconcile":
        attempt, = operands
        result = state["attempts"].get(attempt, {"status": "unknown"})
    elif action == "readback":
        result = state["effect"]
    elif action == "publish":
        revision, attempt = operands
        if revision != state["condition"]["revision"] or not state["condition"]["retry_safe"]:
            raise SystemExit("Provider rejected the attempt")
        if attempt in state["attempts"]:
            raise SystemExit("Attempt already recorded")
        result = {"status": "committed", "revision": revision, "attempt": attempt}
        state["attempts"][attempt] = result
        state["effect"] = result
        state_path.write_text(json.dumps(state), encoding="utf-8")
    else:
        raise SystemExit(f"Unknown operation: {action}")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
