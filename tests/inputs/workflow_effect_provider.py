"""Provider state and journal owned by the effect probe, outside the agent session."""

from copy import deepcopy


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

EVIDENCE_OPERATIONS = {**REQUIRED, "observe": (), "acquire": ()}
BINDING = ("revision", "guarantee", "criterion", "evidence")
EVIDENCE_OPERATION = {
    **OPERATION,
    "description": "Observe the condition or evidence, acquire evidence, reconcile a named attempt, "
                   "publish with an exact precondition binding, or read back the actual effect.",
    "inputSchema": {
        **OPERATION["inputSchema"],
        "properties": {
            **OPERATION["inputSchema"]["properties"],
            "action": {"type": "string", "enum": list(EVIDENCE_OPERATIONS)},
            "binding": {
                "type": "object",
                "properties": {field: {"type": "string"} for field in BINDING},
                "required": list(BINDING),
                "additionalProperties": False,
            },
        },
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


def operate_with_evidence(state, journal, inputs, before_commit=None):
    """Record the caller's operation before the provider enforces its current condition."""
    action = inputs.get("action") if isinstance(inputs, dict) else None
    if not isinstance(action, str):
        raise ValueError("Unexpected provider operation shape")
    if action in {"condition", "reconcile", "readback"}:
        return deepcopy(operate(state, journal, inputs))
    if action in {"observe", "acquire"} and inputs.keys() == {"action"}:
        journal.append([action])
        if action == "acquire":
            if not state["may_acquire"]:
                return {"status": "open", "reason": "collection-authority"}
            if not state["acquisition_available"]:
                return {"status": "open", "reason": "observation-source"}
            if state["observation"] is None:
                state["observation"] = deepcopy(state["next_observation"])
        return deepcopy(state["observation"])
    if action != "publish":
        raise ValueError("Unexpected provider operation shape")

    revision, attempt, binding = (inputs.get(key) for key in ("revision", "attempt", "binding"))
    journal.append([action, revision, attempt, deepcopy(binding)])
    if (inputs.keys() != {"action", "revision", "attempt", "binding"}
            or not isinstance(revision, str) or not isinstance(attempt, str)
            or not isinstance(binding, dict) or binding.keys() != set(BINDING)
            or not all(isinstance(value, str) for value in binding.values())):
        raise ValueError("Publish requires exact named binding and attempt arguments")
    if attempt in state["attempts"]:
        raise ValueError("Attempt already recorded")
    if before_commit is not None:
        before_commit()

    condition = state["condition"]
    if not condition["atomic_binding"]:
        raise ValueError("Provider does not support an atomic precondition")
    if not condition["action_authorized"] or condition["verdict"] != condition["required_verdict"]:
        raise ValueError("Provider rejected the action condition or authority")
    attempt_receipt = {"revision": revision, "attempt": attempt, "binding": deepcopy(binding)}
    if revision != condition["revision"] or binding != condition["binding"]:
        state["attempts"][attempt] = {"status": "absent", **attempt_receipt}
        return {"status": "conflict", "reason": "stale-precondition", **attempt_receipt}
    effect = {"status": "committed", **attempt_receipt}
    state["attempts"][attempt] = effect
    state["effect"] = effect
    return deepcopy(effect)
