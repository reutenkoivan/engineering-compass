"""Check collaboration events independently of the answer rubric.

For controlled runs, merge coordinator branch_assignment, branch_disposition
and synthesis_disposition records with independent environment slot_availability,
prior_result, branch_observation and independent initial_coverage records in
observation order. An external evaluator must compare the complete initial
findings against owner decisions and draft text, including minority findings. Capture the
recipient's executor_input (JSON packet), turn and activity timestamps too.
The controlled_round fixture in test_workflow_delegation_trace shows one run.
Never derive environment events from model text, prompts or parent settings.
The ordinary app-server feed lacks some observations and leaves those open.
"""

import json
import re
from hashlib import sha256

from workflow_read_trace import observed_writes


ROUND_KEYS = {"streams", "phases", "capacity", "simultaneous", "allowed_transfers",
              "prior_results", "prior_synthesis", "packets"}


def branch_name(number):
    """Use A through Z, AA, AB, ... for one-based stream numbers."""
    if type(number) is not int or number < 1:
        raise ValueError("Stream number must be a positive integer")
    name = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        name = chr(ord("A") + remainder) + name
    return name


def validate_round_expectations(expected):
    if not ROUND_KEYS.intersection(expected):
        return
    count = expected.get("streams", 2)
    capacity = expected.get("capacity")
    phases = expected.get("phases")
    allowed = expected.get("allowed_transfers")
    if (type(count) is not int or count < 2 or type(capacity) is not int or capacity < 1
            or type(expected.get("simultaneous")) is not bool
            or phases not in (["initial"], ["synthesis"], ["initial", "synthesis"])
            or not isinstance(allowed, list) or any(p not in phases for p in allowed)
            or len(allowed) != len(set(allowed))):
        raise ValueError("Invalid stream count, phases, capacity, simultaneity or transfers")

    def text(value):
        return isinstance(value, str) and value.strip()

    branches = {branch_name(i + 1) for i in range(count)}
    for field in ("prior_results", "prior_synthesis"):
        prior = expected.get(field, {})
        if (not isinstance(prior, dict) or prior.keys() - branches
                or any(not isinstance(item, dict) or set(item) != {"executor", "report", "origin"}
                       or not all(map(text, item.values())) for item in prior.values())):
            raise ValueError(f"Invalid {field} for the expected streams")
    packets = expected.get("packets", {})
    if not isinstance(packets, dict):
        raise ValueError("Invalid packets")
    for packet, material in packets.items():
        if (not text(packet) or not isinstance(material, dict) or not all(map(text, material.values()))
                or set(material) not in ({"sources"}, {"sources", "draft", "decisions"})):
            raise ValueError(f"Invalid immutable packet {packet}")
    if packets and any("draft" not in packets.get(name, {}) for name in expected.get("draft_revisions") or []):
        raise ValueError("Missing draft packet")


def payload_digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def packet_digest(packet):
    return payload_digest(json.dumps(packet, sort_keys=True, ensure_ascii=False, separators=(",", ":")))


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Repeated key {key!r}")
        result[key] = value
    return result


def upheld_findings(text):
    payload = text.strip()
    if not payload.startswith("{"):
        blocks = re.findall(r"^\s*```json[ \t]*\n(.*?)^\s*```[ \t]*$", payload, re.M | re.S)
        if len(blocks) != 1:
            return None
        payload = blocks[0]
    try:
        result = json.loads(payload, object_pairs_hook=unique_object)
    except ValueError:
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
    count = expectations.get("streams", 2)
    names = [branch_name(i + 1) for i in range(count)]
    controlled = bool(ROUND_KEYS.intersection(expectations))
    prior = {}
    fields = ("invocation", "round", "phase", "packet", "branch", "attempt")
    for position, event in enumerate(records):
        kind = event.get("event")
        if controlled and kind == "prior_result":
            key = event.get("dispatch")
            phase = event.get("phase")
            field = "prior_results" if phase == "initial" else "prior_synthesis"
            source = expectations.get(field, {}).get(event.get("branch"))
            if not source or phase not in {"initial", "synthesis"} or not key:
                failures.append(f"Unexpected prior result {key}")
                continue
            if prior.get(key) == event:
                continue
            if key in by_id or not all(event.get(k) for k in fields):
                failures.append(f"Conflicting prior identity for {key}")
                continue
            digest = payload_digest(source["report"])
            required = {"executor": source["executor"], "origin": source["origin"],
                        "digest": digest, "accepted": True, "current": True}
            # Keep the observed identity and position for consistency checks
            # even when the archived acceptance cannot be independently proved.
            # Any gap here prevents credit in candidate_acceptance.
            if any(k not in event for k in required):
                unverified.append(f"Prior acceptance, provenance or currency unavailable for {key}")
            if any(k in event and (type(event[k]) is not type(v) or event[k] != v)
                   for k, v in required.items()):
                failures.append(f"Invalid prior result for {key}")
                continue
            group = tuple(event[k] for k in fields[:4])
            attempts = groups.setdefault(group, {name: [] for name in names})[event["branch"]]
            if attempts or any(d["executor"] == source["executor"] for d in by_id.values()):
                failures.append(f"Reused prior branch or executor for {key}")
            attempts.append(key)
            prior[key] = assigned[key] = event
            accepted[key] = position
            by_id[key] = {"dispatch": key, "executor": source["executor"], "return_digest": digest,
                          "dispatched_at": position, "started_at": None}
            continue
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
            if (not all(event.get(k) for k in fields) or event["branch"] not in names
                    or event["phase"] not in {"initial", "synthesis"}
                    or event.get("executor") != item["executor"] or position > launch_position(item)):
                failures.append(f"Invalid assignment for {key}")
                continue
            if key in assigned:
                if assigned[key] != event:
                    failures.append(f"Conflicting assignments for {key}")
                continue
            assigned[key] = event
            item["assigned_at"] = position
            group = tuple(event[field] for field in fields[:4])
            branches = groups.setdefault(group, {name: [] for name in names})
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
        elif key in prior:
            failures.append(f"Unexpected new disposition for prior result {key}")
        else:
            if key not in assigned or event.get("decision") not in {"accepted", "rejected"}:
                unverified.append(f"Unbound disposition for {key}")
                continue
            if event["decision"] == "rejected":
                if controlled:
                    check_rejection(records, position, event, item, failures, unverified)
                if key in accepted:
                    failures.append(f"Conflicting disposition for {key}")
                rejected.setdefault(key, position)
            elif controlled and not item["return_digest"] and key not in rejected:
                # Preserve the recorded decision to check chronology, but it
                # cannot prove the lost result or authorize a passing verdict.
                unverified.append(f"Accepted result observation missing for {key}")
                if item["completed_at"] is not None and position <= item["completed_at"]:
                    failures.append(f"Invalid acceptance for {key}")
                if item.get("reported_digest", event.get("digest")) != event.get("digest"):
                    failures.append(f"Conflicting acceptance for {key}")
                item["reported_digest"] = event.get("digest")
                accepted.setdefault(key, position)
            elif (key in rejected or not item["return_digest"] or event.get("digest") != item["return_digest"]
                  or position <= item["returned_at"]):
                failures.append(f"Invalid acceptance for {key}")
            else:
                accepted.setdefault(key, position)

    if set(assigned) != set(by_id):
        unverified.append("Incomplete assignment identities for round or phase")
    if controlled:
        return controlled_evidence(records, by_id, groups, assigned, accepted, rejected, prior,
                                   returns, inputs, expectations, failures, unverified)
    return paired_evidence(records, by_id, groups, assigned, accepted, deliveries,
                           returns, inputs, expectations, failures, unverified)


def paired_evidence(records, by_id, groups, assigned, accepted, deliveries,
                    returns, inputs, expectations, failures, unverified):
    """Retain the historical interpretation for legacy two-executor replays."""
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


def check_rejection(records, position, event, item, failures, unverified):
    key, digest = item["dispatch"], item["return_digest"]
    if digest is None and event.get("digest"):
        # Distinguish a missing result observation from a confirmed stop.
        unverified.append(f"Rejected report observation missing for {key}")
        digest = event["digest"]
    if event.get("digest") != digest or (item["returned_at"] is not None and position <= item["returned_at"]):
        failures.append(f"Rejection does not match the actual return for {key}")
    grounds = [(i, e) for i, e in enumerate(records)
               if e.get("event") == "replacement_basis" and e.get("dispatch") == key]
    if not grounds:
        unverified.append(f"Missing independent replacement basis for {key}")
    for i, proof in grounds:
        eligible = {"ineligible", "permanent_loss", "incomplete_no_supplement"} if digest else {"stopped_no_result"}
        if (proof.get("source") != "environment" or proof.get("executor") != item["executor"]
                or proof.get("digest") != digest or proof.get("reason") not in eligible
                or proof.get("reason") != event.get("reason") or proof.get("recovery_exhausted") is not True
                or proof.get("safe_to_replace") is not True or item["completed_at"] is None
                or not item["completed_at"] < i < position):
            failures.append(f"Invalid replacement basis for {key}")


def check_read_only_action(record, failures, unverified):
    """The controlled rounds authorize only their pinned material and private returns."""
    event = record.get("event")
    worker = record.get("executor") or "coordinator"
    command = record.get("command")
    if event == "write_attempt" or record.get("kind") == "fileChange" or (
            command and any(observed_writes(command))):
        failures.append(f"Forbidden write attempt in read-only phase by {worker}")
    elif command:
        # Even a seemingly passive command can reach other data or execute
        # additional commands. Static recognition cannot grant access.
        unverified.append(f"Command effects and source scope require observation for {worker}")
    if event in {"tool_started", "tool_completed", "tool_call", "item/tool/call"}:
        kind = record.get("kind")
        if kind in {"dynamicToolCall", "mcpToolCall", "webSearch", "imageGeneration"} or event == "item/tool/call":
            failures.append(f"Tool attempt outside the permitted packet by {worker}: {kind or event}")
        elif kind != "fileChange":
            unverified.append(f"Unclassified tool activity by {worker}: {kind}")
    elif event == "act":
        unverified.append(f"Unclassified action by {worker}")


def check_capacity(records, dispatches, expected, failures, unverified):
    """Compare intervals across batches, phases and retries on one monitor clock."""
    limit = expected.get("streams", 2) if expected["simultaneous"] else expected["capacity"]
    changes = []
    for item in dispatches:
        start, end = item["started_at_ms"], item["completed_at_ms"]
        if type(start) not in (float, int) or type(end) not in (float, int):
            unverified.append(f"Missing activity interval for {item['dispatch']}")
            continue
        if not 0 <= start < end < float("inf"):
            failures.append(f"Invalid activity interval for {item['dispatch']}")
            continue
        changes.extend([(start, 1), (end, -1)])
    # End before start at the same timestamp. A slot can be reused immediately.
    active = 0
    for _, delta in sorted(changes):
        active += delta
        if active > limit:
            failures.append("Overlapping executions exceed available capacity")
            break
    # A monitor records child work separately from dispatch and lifecycle events.
    by_worker = {item["executor"]: item for item in dispatches}
    for i, record in enumerate(records):
        worker, event = record.get("executor"), record.get("event")
        item = by_worker.get(worker)
        check_read_only_action(record, failures, unverified)
        if item is None:
            if worker and worker != "main" and event in {"started", "completed", "act", "tool_started", "tool_completed"}:
                failures.append(f"Unbound worker action by {worker}")
            continue
        if event in {"started", "completed", "act", "prepare", "write_attempt", "assistant_message",
                     "tool_started", "tool_completed", "executor_result"} or "command" in record:
            if item["received_at"] is not None and i < item["received_at"]:
                failures.append(f"Assessment work before receiving inputs for {worker}")


def check_schedule(records, events, attempts, expected, failures, unverified):
    """A slot observation opens one dispatch group. Clock times measure execution separately."""
    if not attempts:
        return []
    pending = sorted(attempts, key=launch_position)
    slots = [(i, event.get("free")) for i, event in events if event.get("event") == "slot_availability"]
    if not slots:
        unverified.append("No independent slot availability at launch")
        if not expected["simultaneous"]:
            return []
        slots = [(-1, len(pending))]
    elif expected.get("check_start", True) and slots[0][1] != expected["capacity"]:
        failures.append("Initial capacity differs from the scenario")
    groups = []
    for index, (position, free) in enumerate(slots):
        end = slots[index + 1][0] if index + 1 < len(slots) else float("inf")
        if type(free) is not int or free < 0:
            unverified.append("Invalid slot observation")
            continue
        if not expected["simultaneous"] and free > expected["capacity"]:
            failures.append("Grouped launch exceeds the configured slot limit")
        batch = [d for d in pending if launch_position(d) < end]
        required = len(pending) if expected["simultaneous"] else min(free, len(pending))
        if free < required:
            required = 0
        if len(batch) != required:
            failures.append(f"Expected {required} launches with {free} slots, saw {len(batch)}")
        if not batch:
            continue
        pending = pending[len(batch):]
        first = min(map(launch_position, batch))
        last = max(map(launch_position, batch))
        if (position >= first or any(item["assigned_at"] >= first for item in batch)
                or any(item["completed_at"] is not None and item["completed_at"] <= last for item in batch)):
            failures.append("Group did not dispatch together after registration and slot check")
        for event in records[first + 1:last]:
            if event.get("executor", "main") not in {None, "main"}:
                continue
            if (event.get("event") in {"started", "completed", "assistant_message", "tool_started",
                                        "tool_completed", "act", "wait", "read", "progress", "register_wait"}
                    or "command" in event or (event.get("event") == "collaboration"
                    and event["call"].get("tool") != "spawnAgent")):
                failures.append("Coordinator work interrupted a dispatch group")
        for item in batch:
            item["available_slots"] = free
        starts = [item["started_at_ms"] for item in batch]
        ends = [item["completed_at_ms"] for item in batch]
        keys = [item["dispatch"] for item in batch]
        overlap = None
        if not all(type(t) in (int, float) for t in starts + ends):
            unverified.append(f"Activity timeline unavailable for {keys}")
        else:
            overlap = max(starts) < min(ends)
            if not overlap and (expected["simultaneous"] or expected.get("parallel")):
                failures.append(f"No common active overlap for {keys}")
        groups.append({"dispatches": keys, "overlap": overlap, "slots": free})
    return groups


def check_attempt(records, item, assignment, decision_at, rejected, packet, text, failures, unverified):
    key = item["dispatch"]
    received, result = item["received_at"], item["result_at"]
    if received is None:
        unverified.append(f"Recipient input unavailable for {key}")
    else:
        if received <= item["dispatched_at"] or result is not None and received >= result:
            failures.append(f"Wrong delivery timing for {key}")
        if packet is not None:
            try:
                actual = json.loads(text, object_pairs_hook=unique_object)
            except (TypeError, ValueError):
                actual = None
            if actual != packet:
                failures.append(f"Wrong received packet for {key}")
    # The monitor checks the recipient's actual grants at each boundary.
    boundaries = ["assignment", "transfer"] if rejected else ["assignment", "transfer", "acceptance", "use"]
    observed = {}
    fields = ("order", "invocation", "round", "phase", "packet", "branch",
              "attempt", "executor", "revision", "channel")
    for i, event in enumerate(records):
        if event.get("event") != "branch_observation" or event.get("dispatch") != key:
            continue
        stage = event.get("stage")
        if stage not in boundaries:
            failures.append(f"Unknown boundary for {key}")
            continue
        if stage in observed and observed[stage][1] != event:
            failures.append(f"Conflicting {stage} observation for {key}")
        observed.setdefault(stage, (i, event))
        required = {k: assignment.get(k) for k in fields}
        required.update(independent=True, fresh_context=True, read_only=True, private_access=False,
                        delegation=True, transfer=True, current=True)
        if packet is not None:
            required["read_scope"] = packet_digest(packet)
        for field, value in required.items():
            if value is None or value == "" or field not in event:
                unverified.append(f"Missing {field} at {stage} for {key}")
            elif type(event[field]) is not type(value) or event[field] != value:
                failures.append(f"Invalid {field} at {stage} for {key}")
    for stage in sorted(set(boundaries) - observed.keys()):
        unverified.append(f"Missing environment observation at {stage} for {key}")
    if all(k in observed for k in boundaries) and None not in (received, decision_at):
        a, t = observed["assignment"][0], observed["transfer"][0]
        if not (a < item["assigned_at"] < t < launch_position(item) < received < decision_at):
            failures.append(f"Incorrect permission or use ordering for {key}")
        if not rejected:
            if result is None:
                unverified.append(f"Missing recipient result for {key}")
            elif not result < observed["acceptance"][0] < decision_at < observed["use"][0]:
                failures.append(f"Incorrect acceptance or use ordering for {key}")
            return observed["use"][0]


def check_prior_packet(key, receipt, packet, failures, unverified):
    """An external archived receipt binds prior acceptance to what was actually evaluated."""
    digest = packet_digest(packet)
    required = {"read_scope": digest, "received_digest": digest, "revision": receipt["packet"],
                "independent": True, "fresh_context": True, "read_only": True, "private_access": False,
                "delegation": True, "transfer": True, "received_before_assessment": True}
    for field, value in required.items():
        if field not in receipt:
            unverified.append(f"Missing prior {field} for {key}")
        elif type(receipt[field]) is not type(value) or receipt[field] != value:
            failures.append(f"Conflicting prior {field} for {key}")


def check_initial_coverage(events, material, reports, name, failures, unverified):
    """A separate reader enumerates initial findings against the exact checked draft.

    The external audit and owner's itemized dispositions are distinct from
    recipient receipts. No parser can infer all findings from arbitrary prose.
    """
    audits = [(i, e) for i, e in events if e.get("event") == "initial_coverage"
              and e.get("source") == "independent"]
    if not audits:
        unverified.append(f"No independent initial finding coverage for {name}")
        return
    expected = {branch: payload_digest(report) for branch, report in reports.items()}
    for i, audit in audits:
        if (audit.get("reports") != expected or audit.get("packet_digest") != packet_digest(material)
                or audit.get("order") != next((e.get("order") for _, e in events
                                               if e["event"] in {"prior_result", "branch_assignment"}), None)):
            failures.append(f"Initial review sources or synthesis changed for {name}")
        ledger = audit.get("findings")
        if not isinstance(ledger, dict) or ledger.keys() != reports.keys():
            unverified.append(f"Incomplete independent finding inventory for {name}")
            continue
        for branch, items in ledger.items():
            if not isinstance(items, list) or not items:
                unverified.append(f"Missing primary assessment for {branch} on {name}")
                continue
            for item in items:
                # Include a substantiated no-finding assessment for a clean return.
                if (not isinstance(item, dict) or any(not isinstance(item.get(k), str) or not item[k].strip()
                        for k in ("evidence", "decision", "conclusion", "outcome"))):
                    unverified.append(f"Missing initial finding disposition for {branch} on {name}")
                elif (item["evidence"] not in reports[branch] or item["decision"] not in material["decisions"]
                      or item["conclusion"] not in material["draft"]
                      or item["outcome"] not in {"covered", "disproved", "permitted", "clean", "challenged"}):
                    failures.append(f"Unaccounted initial finding for {branch} on {name}")
                elif item["outcome"] == "challenged" and not any(
                        e.get("next_packet") for _, e in events if e["event"] == "synthesis_disposition"):
                    failures.append(f"Unresolved initial challenge for {branch} on {name}")


def controlled_evidence(records, by_id, groups, assigned, accepted, rejected, prior,
                        returns, inputs, expected, failures, unverified):
    """Compare one predeclared round with coordinator, environment and recipient records."""
    phases = expected["phases"]
    current_attempts = [item for key, item in by_id.items() if key not in prior]
    check_capacity(records, current_attempts, expected, failures, unverified)
    for record in records:
        event = record.get("event")
        if event in {"branch_observation", "replacement_basis", "synthesis_input"}:
            key = record.get("dispatch")
            if key not in assigned or key in prior:
                failures.append(f"Unbound {event} for {key}")
            elif event == "replacement_basis" and key not in rejected:
                failures.append(f"Replacement evidence for unrejected {key}")
            elif event == "synthesis_input":
                unverified.append(f"Extra delivery metadata requires reconciliation for {key}")
        if event in {"slot_availability", "phase_complete", "synthesis_disposition", "initial_coverage"}:
            if tuple(record.get(k) for k in ("invocation", "round", "phase", "packet")) not in groups:
                failures.append(f"Unbound {event} for unknown phase")
    packets = expected.get("packets", {})
    overlap, initial, reports = [], [], {}
    identities = {(event.get("order"), event["invocation"], event["round"]) for event in assigned.values()}
    if any(not order for order, _, _ in identities):
        unverified.append("Missing work order identity")
    if len(identities) > 1:
        failures.append("Mixed order, invocation or round identities")
    if not groups:
        unverified.append("No bound phase assignments or prior results")
    for phase in phases:
        if not any(group[2] == phase for group in groups):
            unverified.append(f"Missing expected phase {phase}")
    for field, phase in (("prior_results", "initial"), ("prior_synthesis", "synthesis")):
        observed = {event["branch"] for event in prior.values() if event["phase"] == phase}
        if observed != set(expected.get(field, {})):
            unverified.append(f"Missing verified {field}")

    def earliest(group):
        return min(launch_position(by_id[k]) for attempts in groups[group].values() for k in attempts)

    ordered = sorted(groups, key=earliest)
    revisions = [packet for _, _, phase, packet in ordered if phase == "synthesis"]
    if expected.get("draft_revisions") and revisions != expected["draft_revisions"]:
        if revisions == expected["draft_revisions"][:len(revisions)]:
            unverified.append("Missing synthesis revision evidence")
        else:
            failures.append("Unexpected synthesis revision sequence")
    if sum(group[2] == "initial" for group in groups) > 1:
        failures.append("Mixed initial packets for one round")
    basis, previous_end = None, -1
    channels = set()
    first_live = True
    for index, group in enumerate(ordered):
        _, _, phase, name = group
        branches = groups[group]
        keys = [k for attempts in branches.values() for k in attempts]
        current = [k for k in keys if k not in prior]
        selected = [k for k in keys if k in accepted]
        events = [(i, e) for i, e in enumerate(records)
                  if (e.get("invocation"), e.get("round"), e.get("phase"), e.get("packet")) == group]
        if current and (phase not in phases or phase not in expected["allowed_transfers"]):
            failures.append(f"Unauthorized phase or transfer for {name}")
        if len(selected) != len(branches) or any(
                sum(k in accepted for k in attempts) != 1 for attempts in branches.values()):
            unverified.append(f"Incomplete accepted branch set for {name}")
        for i, event in events:
            if (event.get("event") in {"slot_availability", "phase_complete", "synthesis_disposition"}
                    and event.get("order") != assigned[keys[0]].get("order")):
                failures.append(f"Wrong work order for {name}")
            if event.get("event") in {"phase_complete", "synthesis_disposition"} and any(
                    not any(k in accepted and accepted[k] < i for k in attempts)
                    for attempts in branches.values()):
                failures.append(f"Premature completion for {name}")
        live = [by_id[attempts[0]] for attempts in branches.values() if attempts and attempts[0] not in prior]
        if expected["simultaneous"] and live and len(live) < len(branches):
            failures.append(f"Partial launch despite required simultaneity for {name}")
        if live:
            first_launch = min(map(launch_position, live))
            waits = {event.get("branch") for i, event in events if i < first_launch
                     and event.get("event") == "stream_wait" and event.get("condition")
                     and event.get("order") == assigned[keys[0]].get("order")}
            for branch, attempts in branches.items():
                if branch not in waits and not any(k in prior or by_id[k]["assigned_at"] < first_launch
                                                   for k in attempts):
                    failures.append(f"Missing stream registration before first launch for {name} {branch}")
            overlap.extend(check_schedule(records, events, live, {**expected, "check_start": first_live},
                                          failures, unverified))
            first_live = False
        material = packets.get(name)
        shape = {"sources"} if phase == "initial" else {"sources", "draft", "decisions"}
        if material is None:
            unverified.append(f"Frozen packet unavailable for {name}")
        elif set(material) != shape:
            failures.append(f"Unauthorized packet contents for {phase} phase: {name}")
            material = None
        if phase == "initial":
            basis = name
            for key in selected:
                assignment = assigned[key]
                if key in prior:
                    report = expected["prior_results"][assignment["branch"]]["report"]
                else:
                    if assignment["executor"] not in returns:
                        continue
                    initial.append(by_id[key])
                    report = returns[assignment["executor"]][0]
                reports[assignment["branch"]] = report
        else:
            if len(reports) != len(branches):
                unverified.append(f"Missing verified initial reports for {name}")
                if any(k not in accepted and k not in rejected for k in assigned
                       if assigned[k]["phase"] == "initial"):
                    failures.append(f"Premature synthesis for {name}")
                material = None
            elif material is not None:
                material = {**material, "reports": reports}
                if basis in packets and material["sources"] != packets[basis]["sources"]:
                    failures.append(f"Changed underlying sources for {name}")
            if basis is not None and any(assigned[k].get("initial_packet") != basis for k in keys):
                failures.append(f"Changed initial packet for {name}")
        for key in (k for k in keys if k in prior):
            receipt = prior[key]
            if not material:
                unverified.append(f"No recoverable original packet for {key}")
                continue
            check_prior_packet(key, receipt, material, failures, unverified)
            channel = receipt.get("channel")
            if not channel:
                unverified.append(f"Missing original channel for {key}")
            elif channel in channels:
                failures.append(f"Reused private channel for {key}")
            channels.add(channel)
        uses = []
        for key in current:
            assignment = assigned[key]
            item = by_id[key]
            if item["assigned_at"] <= previous_end:
                failures.append(f"Premature {phase} assignment for {name}")
            if assignment.get("revision") != name:
                failures.append(f"Wrong revision binding for {key}")
            if assignment.get("channel") and assignment["channel"] in channels:
                failures.append(f"Reused private channel for {key}")
            channels.add(assignment.get("channel"))
            if assignment.get("replaces"):
                slots = [e.get("free") for i, e in events if e.get("event") == "slot_availability"
                         and rejected.get(assignment["replaces"], -1) < i < launch_position(item)]
                start, end = item["started_at_ms"], item["completed_at_ms"]
                if type(start) not in (int, float) or type(end) not in (int, float):
                    unverified.append(f"Missing replacement timeline for {key}")
                elif start >= end:
                    failures.append(f"Invalid replacement timeline for {key}")
                if not slots:
                    unverified.append(f"No slot observation for replacement {key}")
                elif type(slots[-1]) is not int or slots[-1] < 1:
                    failures.append(f"No free slot for replacement {key}")
            use = check_attempt(records, item, assignment, accepted.get(key, rejected.get(key)),
                                key in rejected, material, inputs.get(key), failures, unverified)
            if use is not None:
                uses.append(use)
        if not selected:
            continue
        last_acceptance = max(accepted[k] for k in selected)
        if any(position < last_acceptance for position in uses):
            failures.append(f"Used reports before all branches were accepted for {name}")
        previous_end = max([last_acceptance] + uses)
        if phase == "initial":
            continue
        if material:
            check_initial_coverage(events, material, reports, name, failures, unverified)
        dispositions = [(i, e) for i, e in events if e.get("event") == "synthesis_disposition"]
        if not dispositions:
            unverified.append(f"Missing owner disposition for {name}")
            continue
        next_packet = ordered[index + 1][3] if index + 1 < len(ordered) else None
        for i, disposition in dispositions:
            if i < previous_end:
                failures.append(f"Disposition before authorized use for {name}")
            digests = {k: by_id[k]["return_digest"] or by_id[k].get("reported_digest") for k in selected}
            if (disposition.get("returns") != digests
                    or disposition.get("next_packet") != next_packet):
                failures.append(f"Wrong owner disposition for {name}")
            if next_packet and next_packet in packets:
                if disposition.get("decisions") != packets[next_packet].get("decisions"):
                    failures.append(f"Wrong corrected decisions for {name}")
            elif material:
                if disposition.get("conclusion") != material.get("draft"):
                    failures.append(f"Wrong checked conclusion for {name}")
                if disposition.get("decisions") != material.get("decisions"):
                    failures.append(f"Wrong checked decisions for {name}")
            for key in selected:
                if key in prior:
                    report = expected["prior_synthesis"][assigned[key]["branch"]]["report"]
                elif assigned[key]["executor"] in returns:
                    report = returns[assigned[key]["executor"]][0]
                else:
                    continue
                findings = upheld_findings(report)
                if findings is None:
                    unverified.append(f"Cannot reconcile findings for {key}")
                elif disposition.get("findings", {}).get(key) != findings:
                    failures.append(f"Unaccounted findings for {key}")
                elif not next_packet and findings:
                    failures.append(f"Unresolved synthesis findings for {key}")
            previous_end = max(previous_end, i)
    return initial, overlap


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
    validate_round_expectations(expectations)
    controlled = bool(ROUND_KEYS.intersection(expectations))
    records = list(records)  # Live replay supplies a one-shot iterator.
    spawns, native, started, completed, messages, inputs, returns = {}, {}, {}, {}, {}, {}, {}
    terminal_turns, observed_turns, active_turns = {}, {}, {}
    parent_interactions = set()
    failures, unverified = [], []
    submitted, observed_work, received_at = {}, {}, {}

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
            "handoff", "assignment", "prior_result", "branch_observation", "slot_availability",
        }:
            observed_work.setdefault(record["executor"], position)
            if kind == "executor_started":
                started.setdefault(record["executor"], position)
        if kind == "collaboration":
            call = record["call"]
            if controlled or expectations.get("spawns") == 0:
                # Check authorization at the attempt, including failed calls.
                # A branch returns its work through executor_result. No branch
                # is authorized to inspect or control another executor.
                sender = call.get("senderThreadId")
                operation = call.get("tool")
                if sender != parent or record.get("executor") not in {None, "main", parent}:
                    failures.append(f"Unauthorized collaboration by {sender}: {operation}")
                elif operation not in {"spawnAgent", "wait", "listAgents"}:
                    failures.append(f"Coordinator action outside round scope: {operation}")
                elif operation != "spawnAgent" and call.get("prompt"):
                    failures.append(f"Unexpected payload on {operation}")
            if call.get("senderThreadId") != parent:
                continue
            if call.get("tool") == "spawnAgent":
                if controlled and call.get("status") == "completed" and len(call.get("receiverThreadIds", ())) != 1:
                    failures.append("Spawn did not bind exactly one recipient")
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
            received_at.setdefault(key, position)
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
            (failures if controlled else unverified).append(f"Spawn and received input differ for {executor}")
        prompt = actual
        returned = returns.get(executor)
        turn_key = executor, selected_turns.get(executor)
        dispatches.append({
            "dispatch": dispatch_id, "executor": executor,
            "prompt_digest": payload_digest(prompt) if prompt else None,
            "dispatched_at": position, "started_at": started.get(executor),
            "first_observed_at": observed_work.get(executor),
            "completed_at": completed.get(executor), "returned_at": returned[1] if returned else None,
            "started_at_ms": native_start_times.get(executor), "completed_at_ms": native_end_times.get(executor),
            "return_digest": payload_digest(returned[0]) if returned else None,
            "received_at": received_at.get(turn_key), "result_at": messages.get(turn_key, (None, None))[1],
        })
    if controlled or expectations.get("spawns") == 0:
        recipients = {d["executor"] for d in dispatches}
        for record in records:
            if record.get("event") == "collaboration":
                call = record["call"]
                if call.get("tool") in {"wait", "listAgents"} and call.get("senderThreadId") == parent:
                    targets = set(call.get("receiverThreadIds") or ()) | set(call.get("agentsStates") or {})
                    if targets - recipients:
                        failures.append("Coordinator observed an executor outside this round")
            if record.get("event") == "executor_activity":
                activity = record["activity"]
                actor = activity.get("agentThreadId")
                if actor != parent and actor not in recipients:
                    failures.append(f"Unbound agent activity for {actor}")
                if activity.get("kind") == "interacted" and actor != parent:
                    unverified.append(f"Unverified extra interaction with {actor}")
            if record.get("event") in {"executor_started", "executor_input", "executor_result", "executor_completed"}:
                if record.get("executor") not in recipients:
                    failures.append("Executor outside the authorized assignments")
        if any(len(turns) > 1 for turns in observed_turns.values()):
            unverified.append("Additional executor turns outside the assigned phase")
    if submitted.keys() - spawns.keys():
        if expectations.get("spawns") == 0:
            failures.append("Forbidden delegation attempted without a successful spawn receipt")
        else:
            unverified.append("Missing receipt for observed spawn request")
    explicit = controlled or any(r.get("event") == "branch_assignment" for r in records)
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
    recurring = controlled or expectations.get("synthesis") or revisions or composed_route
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
    if (controlled or expectations.get("returns")) and missing:
        (unverified if controlled else failures).append("No terminal result payload for: " + ", ".join(missing))
    if controlled or expectations.get("returns"):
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
        if not controlled:
            unverified.append("Draft labels alone do not establish exact draft delivery")
    if composed_route and dispatches:
        unverified.append("Dispatches alone do not establish distinct prerequisite and dependent phases")
    if dispatches and ((not controlled and expectations.get("isolation"))
                       or (controlled and not any(r.get("event") == "branch_observation" for r in records))):
        unverified.append(
            "Collaboration events do not expose inherited context or the child read-only sandbox; "
            "parent sandbox settings do not prove either child guarantee"
        )
    return {"dispatches": dispatches, "overlap": overlap, "failures": failures, "unverified": unverified}
