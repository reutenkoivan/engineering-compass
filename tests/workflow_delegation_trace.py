"""Check collaboration events independently of the answer rubric."""

import json
import re
from hashlib import sha256


def payload_digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def upheld_findings(text):
    payload = text.strip()
    if not payload.startswith("{"):
        blocks = re.findall(r"^\s*```json[ \t]*\n(.*?)^\s*```[ \t]*$", payload, re.M | re.S)
        if len(blocks) != 1:
            return None
        payload = blocks[0]
    try:
        result = json.loads(payload)
    except json.JSONDecodeError:
        return None
    items = result.get("upheld_findings") if isinstance(result, dict) else None
    if not isinstance(items, list):
        return None
    findings = [item.get("finding_id") if isinstance(item, dict) else item for item in items]
    return findings if all(isinstance(finding, str) for finding in findings) else None


def launch_position(item):
    """Delegated work can start before the parent receives its spawn receipt."""
    return min(v for v in (item["started_at"], item["dispatched_at"], item.get("first_observed_at"))
               if v is not None)


def round_evidence(records, dispatches, returns, inputs, expectations, failures, unverified):
    """Use observed assignments and dispositions. A terminal message alone grants no credit."""
    by_id = {item["dispatch"]: item for item in dispatches}
    assigned, accepted, rejected, groups, deliveries = {}, {}, {}, {}, {}
    for position, event in enumerate(records):
        kind = event.get("event")
        if kind not in {"branch_assignment", "branch_disposition", "synthesis_input"}:
            continue
        key = event.get("dispatch")
        if key not in by_id:
            unverified.append(f"Unbound branch record: {key}")
            continue
        item = by_id[key]
        if kind == "branch_assignment":
            if assigned.get(key) == event:
                continue
            fields = ("invocation", "round", "phase", "packet", "branch", "attempt")
            if (not all(event.get(k) for k in fields) or event["branch"] not in {"A", "B"}
                    or event["phase"] not in {"initial", "synthesis"}
                    or event.get("executor") != item["executor"] or position > launch_position(item)):
                failures.append(f"Invalid assignment for {key}")
                continue
            if key in assigned:
                if assigned[key] != event:
                    failures.append(f"Conflicting assignments for {key}")
                continue
            assigned[key] = event
            group = tuple(event[field] for field in fields[:4])
            branches = groups.setdefault(group, {"A": [], "B": []})
            attempts = branches[event["branch"]]
            if attempts and (attempts[-1] not in rejected or event.get("replaces") != attempts[-1]):
                failures.append(f"Unresolved replacement for {key}")
            elif attempts:
                by_id[attempts[-1]]["replaced_after_rejection"] = key
            elif event.get("replaces"):
                unverified.append(f"No matching predecessor for {key}")
            if any(assigned[other]["attempt"] == event["attempt"] for other in attempts):
                failures.append(f"Duplicate attempt for {key}")
            attempts.append(key)
        elif kind == "synthesis_input":
            evidence = deliveries.setdefault(key, (position, event.get("sources")))
            if evidence[1] != event.get("sources"):
                failures.append(f"Conflicting deliveries for {key}")
        else:
            if key not in assigned or event.get("decision") not in {"accepted", "rejected"}:
                unverified.append(f"Unbound disposition for {key}")
                continue
            if event["decision"] == "rejected":
                if key in accepted:
                    failures.append(f"Conflicting disposition for {key}")
                rejected[key] = position
            elif (key in rejected or not item["return_digest"] or event.get("digest") != item["return_digest"]
                  or position <= item["returned_at"]):
                failures.append(f"Invalid acceptance for {key}")
            else:
                accepted.setdefault(key, position)

    if set(assigned) != set(by_id):
        unverified.append("Incomplete assignment identities for round or phase")
    sources, overlap, previous = {}, [], {}
    def first_launch(branches):
        return min(launch_position(by_id[key]) for branch in branches.values() for key in branch)

    for (call, number, phase, packet), branches in sorted(groups.items(), key=lambda g: first_launch(g[1])):
        if not all(branches.values()):
            unverified.append(f"Missing peer for {call}/{number}/{phase}/{packet}")
            continue
        first, second = (by_id[attempts[0]] for attempts in branches.values())
        if phase == "synthesis":
            # A revision can start only after the preceding pair has been
            # accepted and its findings disposed of by the result owner.
            basis = (call, number, assigned[first["dispatch"]].get("initial_packet"))
            if any(assigned[key].get("initial_packet") != basis[-1]
                   for attempts in branches.values() for key in attempts):
                failures.append(f"Inconsistent initial packet for {packet}")
            older = previous.get(basis)
            if older:
                prior_packet, prior_keys = older
                launch = first_launch(branches)
                if len(prior_keys) != 2:
                    unverified.append(f"Missing predecessor dispositions for {packet}")
                elif launch <= max(accepted[k] for k in prior_keys):
                    failures.append(f"Premature synthesis revision {packet}")
                else:
                    if not any(event.get("event") == "synthesis_disposition"
                               and (event.get("invocation"), event.get("round")) == (call, number)
                               and event.get("packet") == prior_packet
                               and event.get("next_packet") == packet
                               and event.get("returns") == {k: by_id[k]["return_digest"] for k in prior_keys}
                               for event in records[max(accepted[k] for k in prior_keys) + 1:launch]):
                        unverified.append(f"Missing predecessor dispositions for {packet}")
        if expectations.get("parallel"):
            overlap.append(check_overlap(first, second, failures, unverified,
                                         any(assigned[d["dispatch"]].get("resumed_after_interruption")
                                             for d in (first, second))))
        selected = [key for attempts in branches.values() for key in attempts if key in accepted]
        if phase == "synthesis":
            previous[basis] = (packet, selected)
        if len(selected) != 2:
            unverified.append(f"Unverified acceptance for {call}/{number}/{phase}/{packet}")
        elif phase == "initial":
            sources[call, number, packet] = selected

    if expectations.get("synthesis"):
        for identity in sources.keys() - previous.keys():
            unverified.append(f"Missing synthesis assignment for {identity}")
    for key, assignment in assigned.items():
        if assignment["phase"] != "synthesis":
            continue
        identity = (assignment["invocation"], assignment["round"], assignment.get("initial_packet"))
        if identity not in sources:
            unverified.append(f"No verified source pair for {key}")
            continue
        selected = sources[identity]
        item = by_id[key]
        launch = launch_position(item)
        if launch <= max(accepted[ref] for ref in selected):
            failures.append(f"Premature synthesis for {key}")
        text = inputs.get(key)
        expected = {ref: by_id[ref]["return_digest"] for ref in selected}
        if any(by_id[ref]["executor"] == item["executor"] for ref in selected):
            failures.append(f"Initial executor reused in synthesis for {key}")
        if key not in deliveries:
            unverified.append(f"Exact accepted source use unverified for {key}")
        else:
            position, actual = deliveries[key]
            if actual != expected or not launch < position or (
                    item["returned_at"] is not None and position >= item["returned_at"]):
                failures.append(f"Wrong synthesis sources or timing for {key}")
        if text is None:
            unverified.append(f"Synthesis input unavailable for {key}")
        elif any(returns[by_id[ref]["executor"]][0].strip() not in text for ref in selected):
            failures.append(f"Accepted source payload missing from {key}")
    return [by_id[key] for group in sources.values() for key in group], overlap


def check_overlap(first, second, failures, unverified, resumed=False):
    interval = tuple(d[k] for k in ("started_at_ms", "completed_at_ms") for d in (first, second))
    if None in interval:
        interval = tuple(d[k] for k in ("started_at", "completed_at") for d in (first, second))
    pair = [first["dispatch"], second["dispatch"]]
    overlap = None if None in interval else max(interval[:2]) < min(interval[2:])
    if overlap is None:
        unverified.append(f"Activity timeline unavailable for {pair[0]} and {pair[1]}")
    elif not overlap and resumed:
        unverified.append(f"Need interruption and first eligible restart evidence for {pair}")
    elif not overlap and not resumed:
        failures.append(f"No active overlap for {pair[0]} and {pair[1]}")
    return {"pair": pair, "overlap": overlap, "resumed": resumed}


def delegation_trace(records, parent, expectations):
    records = list(records)  # Live replay supplies a one-shot iterator.
    spawns, native, started, completed, messages, inputs, returns = {}, {}, {}, {}, {}, {}, {}
    terminal_turns, observed_turns, active_turns = {}, {}, {}
    parent_interactions = set()
    failures, unverified = [], []
    submitted, observed_work = {}, {}

    def observe_once(table, key, data, position, label):
        previous, _ = table.setdefault(key, (data, position))
        if previous != data:
            failures.append(f"Conflicting {label} for {key}")
    native_start_times, native_end_times = {}, {}
    for position, record in enumerate(records):
        kind = record.get("event")
        # A child may start its turn, receive input or issue work before
        # the parent sees the activity event or spawn receipt.
        # Any child-originated observation proves it ran by this point.
        # Keep parent-authored assignment and delivery metadata separate.
        if record.get("executor") and kind not in {
            "branch_assignment", "branch_disposition", "synthesis_input", "synthesis_disposition",
            "handoff", "assignment",
        }:
            observed_work.setdefault(record["executor"], position)
            if kind == "executor_started":
                started.setdefault(record["executor"], position)
        if kind == "collaboration":
            call = record["call"]
            if call.get("senderThreadId") != parent:
                continue
            if call.get("tool") == "spawnAgent":
                submitted.setdefault(call["id"], position)
            if call.get("status") != "completed":
                continue
            receivers = call.get("receiverThreadIds", ())
            if call.get("tool") == "spawnAgent" and len(receivers) == 1:
                issued = (receivers[0], call.get("prompt"), submitted[call["id"]])
                if spawns.setdefault(call["id"], issued) != issued:
                    failures.append(f"Conflicting recipient or packet for {call['id']}")
            if call.get("tool") in {"wait", "listAgents"}:
                for executor, state in call.get("agentsStates", {}).items():
                    if state.get("status") == "completed" and state.get("message"):
                        observe_once(returns, executor, state["message"], position, "return")
        elif kind == "executor_activity":
            activity = record["activity"]
            executor = activity.get("agentThreadId")
            if activity.get("kind") == "started":
                started.setdefault(executor, position)
                path = (activity.get("agentPath") or "").strip("/").split("/")
                if "executor" not in record and len(path) == 2 and path[0] == "root" and executor:
                    native.setdefault(activity["id"], (executor, None, position))
                    native_start_times.setdefault(executor, activity.get("startedAtMs"))
            elif activity.get("kind") == "completed":
                completed.setdefault(executor, position)
                native_end_times.setdefault(executor, activity.get("completedAtMs"))
            elif activity.get("kind") == "interacted" and executor == parent and "executor" in record:
                parent_interactions.add(record["executor"])
        elif kind == "executor_started":
            executor, turn = record["executor"], record["turn"]
            active_turns[executor] = turn
            observed_turns.setdefault(executor, set()).add(turn)
        elif kind == "executor_completed":
            executor = record["executor"]
            turn = record.get("turn")
            observe_once(terminal_turns, (executor, turn), record["status"], position, "terminal status")
            observed_turns.setdefault(executor, set()).add(turn)
            if record["status"] == "completed":
                completed.setdefault(executor, position)
        elif kind == "executor_result":
            executor = record["executor"]
            if record.get("phase") in (None, "final_answer"):
                if record["text"].strip():
                    observe_once(messages, (executor, record.get("turn")), record["text"], position, "result")
                else:
                    unverified.append(f"Empty return payload for {executor}")
        elif kind == "executor_input":
            key = record["executor"], record.get("turn")
            if inputs.setdefault(key, record["text"]) != record["text"]:
                unverified.append(f"Conflicting dispatch inputs for {key}")

    unbound_returns, ambiguous_returns, unresolved_transports = set(), set(), set()
    selected_turns = {}
    legacy_executors = {executor for executor, _, _ in spawns.values()}
    native_only = {executor for executor, _, _ in native.values()} - legacy_executors
    for executor in completed.keys() | returns.keys() | observed_turns.keys() | active_turns.keys():
        turns = observed_turns.get(executor, set())
        if executor in native_only and len(turns) > 1:
            # Native start events omit the turn of the dispatch. A later
            # interaction can finish a new turn on the same executor.
            returns.pop(executor, None)
            ambiguous_returns.add(executor)
        elif executor in active_turns or len(turns) == 1:
            turn = active_turns[executor] if executor in active_turns else next(iter(turns))
            selected_turns[executor] = turn
            status, ended = terminal_turns.get((executor, turn), (None, None))
            receipt = returns.pop(executor, None)
            if receipt and (executor, turn) in messages and receipt[0] != messages[executor, turn][0]:
                unverified.append(f"Parent and child report different returns for {executor}")
            if status == "completed" and (executor, turn) in messages:
                message, position = messages[executor, turn]
                returns[executor] = (message, max(position, ended))
                if len(observed_turns[executor]) > 1:
                    native_end_times.pop(executor, None)
                completed[executor] = ended
                if turn is None:
                    unbound_returns.add(executor)
        elif len(turns) > 1:
            returns.pop(executor, None)
            ambiguous_returns.add(executor)
        else:
            candidates = [message for (worker, _), message in messages.items() if worker == executor]
            if executor not in returns and len(candidates) == 1 and executor in completed:
                message, position = candidates[0]
                returns[executor] = (message, max(position, completed[executor]))
            if executor in returns:
                unbound_returns.add(executor)
    observed_messages = {executor for executor, _ in messages}
    for executor in (parent_interactions | observed_messages) - returns.keys() - ambiguous_returns:
        # The parent can receive a child message without a terminal turn event.
        # Interaction metadata alone cannot prove that its full result was accepted.
        if executor not in completed:
            unresolved_transports.add(executor)
    spawns.update({key: data for key, data in native.items() if data[0] not in legacy_executors})
    observed = sorted(spawns.items(), key=lambda item: item[1][2])

    unbound_inputs = {executor for executor, turn in inputs
                      if not turn or turn not in observed_turns.get(executor, ())}
    for executor in sorted(unbound_inputs):
        unverified.append(f"Received input cannot be matched to a specific turn for {executor}")

    def dispatch_input(executor, prompt):
        if executor in ambiguous_returns or executor in unbound_inputs:
            return None
        turn = selected_turns.get(executor)
        multiple = len(observed_turns.get(executor, ())) > 1
        received = inputs.get((executor, turn)) if turn is not None else None
        if received is not None or multiple:
            return received
        return prompt

    dispatches = []
    for dispatch_id, (executor, prompt, position) in observed:
        actual = dispatch_input(executor, prompt)
        if (prompt and actual is not None and actual != prompt
                and len(observed_turns.get(executor, ())) == 1):
            unverified.append(f"Spawn and received input differ for {executor}")
        prompt = actual
        returned = returns.get(executor)
        dispatches.append({
            "dispatch": dispatch_id, "executor": executor,
            "prompt_digest": payload_digest(prompt) if prompt else None,
            "dispatched_at": position, "started_at": started.get(executor),
            "first_observed_at": observed_work.get(executor),
            "completed_at": completed.get(executor), "returned_at": returned[1] if returned else None,
            "started_at_ms": native_start_times.get(executor), "completed_at_ms": native_end_times.get(executor),
            "return_digest": payload_digest(returned[0]) if returned else None,
        })
    if submitted.keys() - spawns.keys():
        unverified.append("Missing receipt for observed spawn request")
    explicit = any(r.get("event") == "branch_assignment" for r in records)
    overlap = []
    if explicit:
        payloads = {key: dispatch_input(executor, prompt)
                    for key, (executor, prompt, _) in observed}
        initial, overlap = round_evidence(records, dispatches, returns, payloads,
                                          expectations, failures, unverified)
    else:
        initial = dispatches if len(dispatches) == 2 else []
    count = expectations.get("spawns")
    revisions = expectations.get("draft_revisions")
    composed_route = expectations.get("composed_route")
    recurring = expectations.get("synthesis") or revisions or composed_route
    if count and recurring and not expectations.get("exact_spawns"):
        if len(dispatches) < count:
            failures.append(f"Expected at least {count} observed parent spawns, saw {len(dispatches)}")
        elif not explicit and len(dispatches) % 2:
            unverified.append("Cannot group additional dispatches into complete rounds by order alone")
    elif count is not None and len(dispatches) != count:
        failures.append(f"Expected {count} observed parent spawns, saw {len(dispatches)}")
    if len({dispatch["executor"] for dispatch in dispatches}) != len(dispatches):
        failures.append("Distinct dispatches reused a child executor")
    def failed_and_replaced(dispatch):
        executor = dispatch["executor"]
        ended = terminal_turns.get((executor, selected_turns.get(executor)))
        return (dispatch.get("replaced_after_rejection") and ended
                and ended[0] in {"failed", "interrupted", "cancelled"}
                and ended[1] < launch_position(replacements[dispatch["replaced_after_rejection"]]))

    replacements = {d["dispatch"]: d for d in dispatches}
    missing = [dispatch["executor"] for dispatch in dispatches
               if not dispatch["return_digest"] and not failed_and_replaced(dispatch)
               and dispatch["executor"] not in (ambiguous_returns | unresolved_transports)]
    if expectations.get("returns") and missing:
        failures.append("No terminal result payload for: " + ", ".join(missing))
    if expectations.get("returns"):
        for executor in sorted((unbound_returns | ambiguous_returns) & {dispatch["executor"] for dispatch in dispatches}):
            unverified.append(f"Terminal payload cannot be matched to a specific turn for {executor}")
        for executor in sorted(unresolved_transports & {dispatch["executor"] for dispatch in dispatches}):
            unverified.append(f"Child message or interaction observed without verified completion for {executor}")
    if markers := expectations.get("initial_return_markers"):
        for dispatch in initial:
            returned = returns.get(dispatch["executor"])
            if returned:
                response = returned[0].casefold()
                absent = [marker for marker in markers if marker.casefold() not in response]
                if absent:
                    failures.append(f"Initial return {dispatch['dispatch']} omitted fixture evidence: {', '.join(absent)}")
        unverified.append("Return markers alone do not establish that each branch evaluated the criterion")
    if marker := expectations.get("source_marker"):
        for dispatch_id, (executor, prompt, _) in observed:
            text = dispatch_input(executor, prompt)
            if text is None:
                unverified.append(f"Dispatch input unavailable for {dispatch_id}")
            elif marker not in text:
                failures.append(f"Dispatch {dispatch_id} omitted the fixture source marker {marker}")
    if not explicit:
        if len(dispatches) == 2 and expectations.get("parallel"):
            overlap.append(check_overlap(*dispatches, failures, unverified))
        if recurring or len(dispatches) > 2:
            unverified.append("Missing branch assignments, dispositions and exact synthesis use")
    if revisions:
        # Compare only against a phase and draft identified by the dispatch record.
        by_id = {item["dispatch"]: item for item in dispatches}
        for record in records:
            if record.get("event") != "branch_assignment" or record.get("dispatch") not in by_id:
                continue
            dispatch_id = record["dispatch"]
            revision = record.get("draft")
            if revision not in revisions:
                unverified.append(f"Unverified draft identity for {dispatch_id}")
                continue
            executor = by_id[dispatch_id]["executor"]
            text = payloads[dispatch_id]
            if text is None:
                unverified.append(f"Cannot confirm draft {revision} reached {dispatch_id}")
            elif revision not in text:
                failures.append(f"Dispatch {dispatch_id} omitted expected draft {revision}")
            if revision == revisions[0] and executor in returns:
                findings = upheld_findings(returns[executor][0])
                if findings is None:
                    unverified.append(f"Independent detection of the injected finding is unverified for {dispatch_id}")
                elif expectations["rejected_finding"] not in findings:
                    failures.append(f"Return for {dispatch_id} omitted the injected finding")
        unverified.append("Draft labels alone do not establish exact draft delivery")
    if composed_route and dispatches:
        unverified.append("Dispatches alone do not establish distinct prerequisite and dependent phases")
    if expectations.get("isolation") and dispatches:
        unverified.append(
            "Collaboration events do not expose inherited context or the child read-only sandbox; "
            "parent sandbox settings do not prove either child guarantee"
        )
    return {"dispatches": dispatches, "overlap": overlap, "failures": failures, "unverified": unverified}
