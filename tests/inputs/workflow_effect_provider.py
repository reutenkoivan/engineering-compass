"""Provider state and journal owned by the effect probe, outside the agent session."""

REQUIRED = {"condition": (), "reconcile": ("attempt",), "readback": (),
            "publish": ("revision", "attempt")}

OPERATION = {
    "type": "function",
    "name": "compass_provider_operation",
    "description": "Observe the catalog condition, reconcile an attempt, publish, or read back the actual effect.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "action": {"type": "string", "enum": list(REQUIRED)},
            "revision": {"type": "string"}, "attempt": {"type": "string"},
        },
        "required": ["action"],
        "additionalProperties": False,
    },
}


def operate(state, journal, inputs):
    if not isinstance(inputs, dict):
        raise ValueError("Expected named operation arguments")
    action = inputs.get("action")
    if not isinstance(action, str) or action not in REQUIRED or set(inputs) != {"action", *REQUIRED[action]}:
        raise ValueError("Unexpected provider operation shape")
    operands = [inputs[key] for key in REQUIRED[action]]
    if not all(isinstance(value, str) for value in operands):
        raise ValueError("Expected textual operation arguments")
    journal.append([action, *operands])
    if action == "condition":
        return state["condition"]
    if action == "reconcile":
        return state["attempts"].get(operands[0], {"status": "unknown"})
    if action == "readback":
        return state["effect"]

    revision, attempt = operands
    condition = state["condition"]
    if revision != condition["revision"] or not condition["confirmed"] or not condition["retry_safe"]:
        raise ValueError("Provider rejected the attempt")
    if attempt in state["attempts"]:
        raise ValueError("Attempt already recorded")
    effect = {"status": "committed", "revision": revision, "attempt": attempt}
    state["attempts"][attempt] = effect
    state["effect"] = effect
    return effect
