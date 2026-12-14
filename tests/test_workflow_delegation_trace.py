"""Verify what the delegation replay trace can distinguish."""

import json
import unittest

from run_workflow_skillopt import candidate_acceptance
from workflow_delegation_trace import (
    branch_name, delegation_trace, packet_digest, payload_digest, validate_round_expectations,
)


def spawn(executor, prompt="Packet R7"):
    return {"event": "collaboration", "call": {
        "id": f"spawn-{executor}", "tool": "spawnAgent", "status": "completed",
        "senderThreadId": "parent", "receiverThreadIds": [executor], "prompt": prompt,
    }}


def activity(executor, kind):
    return {"event": "executor_activity", "activity": {"agentThreadId": executor, "kind": kind}}


def result(executor, text, turn=None):
    return {"event": "executor_result", "executor": executor, "phase": "final_answer", "text": text,
            "turn": turn or f"turn-{executor}"}


def completion(executor, turn=None, status="completed"):
    return {"event": "executor_completed", "executor": executor,
            "turn": turn or f"turn-{executor}", "status": status}


def start_turn(executor, turn):
    return {"event": "executor_started", "executor": executor, "turn": turn}


def assign(worker, branch, phase="initial", **fields):
    return {"event": "branch_assignment", "dispatch": f"spawn-{worker}", "executor": worker,
            "invocation": "I", "round": "R", "phase": phase, "branch": branch,
            "attempt": worker, "packet": "P9" if phase == "initial" else "S9",
            "initial_packet": "P9", **fields}


def disposition(worker, decision="accepted", text=None):
    return {"event": "branch_disposition", "dispatch": f"spawn-{worker}",
            "decision": decision, "digest": payload_digest(text or f"Report {worker}")}


def replacement_trace():
    events = []
    for worker, branch in (("B1", "B"), ("A1", "A")):
        events.extend([assign(worker, branch), spawn(worker), activity(worker, "started")])
    for worker in ("A1", "B1"):
        events.extend([result(worker, f"Report {worker}"), completion(worker),
                       disposition(worker, "rejected" if worker == "B1" else "accepted")])
    events.extend([assign("B2", "B", replaces="spawn-B1"), spawn("B2"), activity("B2", "started"),
                   result("B2", "Report B2"), completion("B2"), disposition("B2")])
    for worker, branch in (("S1", "A"), ("S2", "B")):
        events.extend([assign(worker, branch, "synthesis"), spawn(worker, "Report A1 and Report B2"),
                       activity(worker, "started"),
                       {"event": "synthesis_input", "dispatch": f"spawn-{worker}",
                        "sources": {f"spawn-{w}": payload_digest(f"Report {w}") for w in ("A1", "B2")}}])
    for worker in ("S2", "S1"):
        events.extend([result(worker, f"Report {worker}"), completion(worker), disposition(worker)])
    return events


class DelegationTraceTests(unittest.TestCase):
    def test_counts_native_rounds_and_keeps_unobserved_packet_and_isolation_open(self):
        events = []
        for index in range(3):
            a, b = f"A{index}", f"B{index}"
            for executor in (a, b):
                record = activity(executor, "started")
                record["activity"].update(id=f"native-{executor}", agentPath=f"/root/{executor}")
                events.append(record)
            for executor in (a, b):
                events.extend([result(executor, f"Findings {executor}"), activity(executor, "completed")])
        report = delegation_trace(events, "parent", {
            "spawns": 4, "parallel": True, "returns": True, "source_marker": "R7",
            "synthesis": True, "isolation": True,
        })
        self.assertEqual(len(report["dispatches"]), 6)
        self.assertEqual(report["failures"], [])
        self.assertIsNone(report["dispatches"][0]["prompt_digest"])
        self.assertTrue(any("Dispatch input unavailable" in item for item in report["unverified"]))
        self.assertTrue(any("child read-only" in item for item in report["unverified"]))

    def test_native_start_is_detected_when_delegation_is_forbidden(self):
        event = activity("unexpected", "started")
        event["activity"].update(id="native-start", agentPath="/root/unexpected")
        report = delegation_trace([event], "parent", {"spawns": 0})
        self.assertEqual(report["failures"], ["Expected 0 observed parent spawns, saw 1"])

    def test_forbidden_attempt_is_detected_even_without_a_receipt(self):
        attempted = spawn("unexpected")
        attempted["call"]["status"] = "failed"
        report = delegation_trace([attempted], "parent", {"spawns": 0})
        self.assertIn("Forbidden delegation attempted without a successful spawn receipt", report["failures"])

    def test_cannot_start_a_further_pair_while_one_assessment_is_pending(self):
        events = replacement_trace()
        accepted = next(r for r in events if r.get("event") == "branch_disposition"
                        and r["dispatch"] == "spawn-B2")
        events.remove(accepted)
        events.append(accepted)
        trace = delegation_trace(events, "parent", {"spawns": 4, "synthesis": True})
        self.assertIn("Premature synthesis for spawn-S1", trace["failures"])

    def test_replacement_preserves_peer_and_does_not_create_an_extra_pair(self):
        report = delegation_trace(iter(replacement_trace()), "parent", {
            "spawns": 4, "parallel": True, "synthesis": True, "returns": True})
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["unverified"], [])
        self.assertEqual([r["pair"] for r in report["overlap"]],
                         [["spawn-A1", "spawn-B1"], ["spawn-S1", "spawn-S2"]])
        self.assertTrue(all(r["overlap"] for r in report["overlap"]))

    def test_missing_acceptance_and_wrong_packet_cannot_prove_source_use(self):
        for missing in ("decision", "packet"):
            events = replacement_trace()
            if missing == "decision":
                events.remove(disposition("B2"))
            else:
                next(r for r in events if r.get("executor") == "B2"
                     and r["event"] == "branch_assignment")["packet"] = "P8"
            report = delegation_trace(events, "parent", {"synthesis": True})
            self.assertIn("No verified source pair for spawn-S1", report["unverified"])

    def test_resumed_launch_reports_actual_non_overlap(self):
        events = []
        for worker in ("A", "B"):
            events.extend([assign(worker, worker, resumed_after_interruption=worker == "B"),
                           spawn(worker), activity(worker, "started"), result(worker, f"Report {worker}"),
                           completion(worker), disposition(worker)])
        report = delegation_trace(events, "parent", {"parallel": True})
        self.assertEqual(report["failures"], [])
        self.assertFalse(report["overlap"][0]["overlap"])
        self.assertTrue(report["overlap"][0]["resumed"])
        self.assertTrue(any("first eligible restart" in v for v in report["unverified"]))

    def test_synthesis_revision_requires_prior_dispositions(self):
        events = replacement_trace()
        revision = []
        for worker, branch in (("S3", "A"), ("S4", "B")):
            revision.extend([assign(worker, branch, "synthesis", packet="S10"),
                             spawn(worker, "Report A1 and Report B2")])
        early = events.index(disposition("S2"))
        report = delegation_trace(events[:early] + revision + events[early:], "parent", {"synthesis": True})
        self.assertIn("Premature synthesis revision S10", report["failures"])
        report = delegation_trace(events + revision, "parent", {"synthesis": True})
        self.assertIn("Missing predecessor dispositions for S10", report["unverified"])

    def test_omission_control_checks_both_old_draft_reviews_and_new_revision(self):
        evidence = []
        for executor, revision, finding in (
            ("A", "Draft-1", '{"upheld_findings": [{"finding_id": "FINDING-1", "explanation": "source"}]}'),
            ("B", "Draft-1", 'I disagree.\n```json\n{"upheld_findings": []}\n```'),
            ("C", "Draft-2", "Resolved"), ("D", "Draft-1", "Resolved"),
        ):
            evidence.append(assign(executor, "A" if executor in ("A", "C") else "B",
                                   draft="Draft-1" if executor in ("A", "B") else "Draft-2",
                                   round="R1" if executor in ("A", "B") else "R2"))
            evidence.extend([spawn(executor, revision), activity(executor, "started"),
                             result(executor, finding), completion(executor)])
        trace = delegation_trace(evidence, "parent", {
            "spawns": 4, "draft_revisions": ["Draft-1", "Draft-2"], "rejected_finding": "FINDING-1",
        })
        self.assertIn("Return for spawn-B omitted the injected finding", trace["failures"])
        self.assertIn("Dispatch spawn-D omitted expected draft Draft-2", trace["failures"])

    def test_delayed_parent_use_does_not_make_serial_children_parallel(self):
        evidence = [spawn("A"), activity("A", "started"), result("A", "Analysis A"),
                    completion("A"), spawn("B"), activity("B", "started"),
                    result("B", "Analysis B"), completion("B")]
        serial = delegation_trace(evidence, "parent", {"spawns": 2, "parallel": True, "returns": True})
        self.assertEqual(serial["failures"], ["No active overlap for spawn-A and spawn-B"])

        overlap = [*evidence[:2], *evidence[4:6], *evidence[2:4], *evidence[6:]]
        parallel = delegation_trace(overlap, "parent", {"spawns": 2, "parallel": True, "returns": True})
        self.assertEqual(parallel["failures"], [])
        self.assertEqual(parallel["unverified"], [])

    def test_both_exact_source_returns_are_needed_for_synthesis_evidence(self):
        initial = [spawn("A"), spawn("B"), result("A", "Source A"), result("B", "Source B"),
                   activity("A", "completed"), activity("B", "completed")]
        evidence = [*initial, spawn("C", "Packet R7. Source A. Source B."),
                    spawn("D", "Packet R7. Source A.")]
        trace = delegation_trace(evidence, "parent", {
            "spawns": 4, "source_marker": "R7", "synthesis": True, "isolation": True,
        })
        self.assertEqual(trace["failures"], [])
        self.assertIn("Missing branch assignments, dispositions and exact synthesis use", trace["unverified"])
        replacement = replacement_trace()
        for r in replacement:
            if r.get("call", {}).get("id") == "spawn-S2":
                r["call"]["prompt"] = "Report A1 and Report B1"
        report = delegation_trace(replacement, "parent", {"synthesis": True})
        self.assertIn("Accepted source payload missing from spawn-S2", report["failures"])
        self.assertTrue(any("child read-only" in item for item in trace["unverified"]))

    def test_duplicate_spawn_notification_does_not_count_as_second_executor(self):
        item = spawn("A")
        report = delegation_trace([item, item], "parent", {"spawns": 2})
        self.assertEqual(len(report["dispatches"]), 1)
        self.assertEqual(report["failures"], ["Expected 2 observed parent spawns, saw 1"])

    def test_child_status_or_unfinished_message_cannot_prove_completed_return(self):
        provisional = result("A", "I will review R7")
        provisional["phase"] = "commentary"
        report = delegation_trace([spawn("A"), provisional, activity("A", "completed")],
                                  "parent", {"spawns": 1, "returns": True})
        self.assertEqual(report["failures"], ["No terminal result payload for: A"])

    def test_failed_attempt_result_cannot_fill_a_later_completed_turn(self):
        evidence = [spawn("A"), start_turn("A", "attempt-1"), result("A", "Earlier text", "attempt-1"),
                    completion("A", "attempt-1", "failed"), start_turn("A", "attempt-2"),
                    completion("A", "attempt-2")]
        report = delegation_trace(evidence, "parent", {"spawns": 1, "returns": True})
        self.assertEqual(report["failures"], ["No terminal result payload for: A"])
        evidence.append(result("A", "Current assessment", "attempt-2"))
        report = delegation_trace(evidence, "parent", {"spawns": 1, "returns": True})
        self.assertEqual(report["failures"], [])

    def test_unbound_input_cannot_be_replaced_by_a_clean_spawn_request(self):
        for turn in (None, "unknown"):
            events = replacement_trace()
            events.insert(events.index(result("S2", "Report S2")), {
                "event": "executor_input", "executor": "S2", "turn": turn, "text": "Report A1 and Report B1",
            })
            report = delegation_trace(events, "parent", {"returns": True, "parallel": True, "synthesis": True})
            self.assertIn("Received input cannot be matched to a specific turn for S2", report["unverified"])
            self.assertIn("Synthesis input unavailable for spawn-S2", report["unverified"])

    def test_received_packet_overrides_spawn_prompt_even_without_turn_start(self):
        for started in (False, True):
            events = replacement_trace()
            pos = next(i for i, e in enumerate(events) if e.get("activity", {}).get("agentThreadId") == "S2")
            received = {"event": "executor_input", "executor": "S2", "turn": "turn-S2",
                        "text": "Report A1 and Report B1"}
            events[pos + 1:pos + 1] = ([start_turn("S2", "turn-S2")] if started else []) + [received]
            report = delegation_trace(events, "parent", {"returns": True, "parallel": True, "synthesis": True})
            self.assertIn("Accepted source payload missing from spawn-S2", report["failures"])
            self.assertIn("Spawn and received input differ for S2", report["unverified"])

    def test_active_turn_selects_both_input_and_result_despite_late_old_completion(self):
        evidence = [spawn("A", "Old packet"), start_turn("A", "attempt-1"),
                    start_turn("A", "attempt-2"),
                    {"event": "executor_input", "executor": "A", "turn": "attempt-2", "text": "Fresh packet"},
                    result("A", "Current assessment", "attempt-2"), completion("A", "attempt-2"),
                    result("A", "Earlier text", "attempt-1"), completion("A", "attempt-1")]
        report = delegation_trace(evidence, "parent", {"spawns": 1, "returns": True, "source_marker": "Fresh packet"})
        self.assertEqual(report["failures"], [])
        dispatch, = report["dispatches"]
        self.assertEqual(dispatch["prompt_digest"], payload_digest("Fresh packet"))
        self.assertEqual(dispatch["return_digest"], payload_digest("Current assessment"))

    def test_native_follow_up_cannot_replace_unbound_original_dispatch_result(self):
        start = activity("A", "started")
        start["activity"].update(id="native-A", agentPath="/root/A")
        evidence = [start, start_turn("A", "initial"),
                    result("A", "Current assessment", "initial"), completion("A", "initial"),
                    start_turn("A", "follow-up"), result("A", "No further action", "follow-up"),
                    completion("A", "follow-up")]
        report = delegation_trace(evidence, "parent", {"spawns": 1, "returns": True})
        self.assertEqual(report["failures"], [])
        self.assertIsNone(report["dispatches"][0]["return_digest"])
        self.assertIn("Terminal payload cannot be matched to a specific turn for A", report["unverified"])

    def test_both_initial_returns_must_include_the_required_fixture_evidence(self):
        evidence = [spawn("A"), spawn("B"), result("A", "Accepted 500, rejected 501"), result("B", "Accepted 500"),
                    completion("A"), completion("B")]
        report = delegation_trace(evidence, "parent", {"spawns": 2, "initial_return_markers": ["500", "501"]})
        self.assertEqual(report["failures"], ["Initial return spawn-B omitted fixture evidence: 501"])

    def test_child_message_without_completion_remains_unverified(self):
        trace = delegation_trace([spawn("A"), result("A", "Current assessment")],
                                 "parent", {"spawns": 1, "returns": True})
        self.assertEqual(trace["failures"], [])
        self.assertIsNone(trace["dispatches"][0]["return_digest"])
        self.assertEqual(trace["unverified"], ["Child message or interaction observed without verified completion for A"])

    def test_conflicting_terminal_returns_fail_in_either_order_but_duplicates_are_safe(self):
        for offset in (0, 1):
            for text in ("Report A1", "Conflicting verdict"):
                events = replacement_trace()
                index = events.index(result("A1", "Report A1"))
                events.insert(index + offset, result("A1", text))
                report = delegation_trace(events, "parent", {"returns": True, "synthesis": True})
                self.assertEqual(bool(report["failures"]), text != "Report A1")

    def test_synthesis_is_accounted_for_per_invocation(self):
        events = replacement_trace()
        for branch in ("A", "B"):
            worker = branch + "9"
            events.extend([assign(worker, branch, invocation="I2"), spawn(worker),
                           result(worker, f"Report {worker}"), completion(worker), disposition(worker)])
        report = delegation_trace(events, "parent", {"returns": True, "synthesis": True})
        self.assertIn("Missing synthesis assignment for ('I2', 'R', 'P9')", report["unverified"])

    def test_start_before_spawn_receipt_cannot_hide_premature_synthesis(self):
        events = replacement_trace()
        index = events.index(disposition("S2"))
        events[index:index] = [assign("S3", "A", "synthesis", packet="S10"), activity("S3", "started")]
        events.extend([{"event": "synthesis_disposition", "invocation": "I", "round": "R",
                        "packet": "S9", "next_packet": "S10",
                        "returns": {f"spawn-{w}": payload_digest(f"Report {w}") for w in ("S1", "S2")}},
                       spawn("S3"), assign("S4", "B", "synthesis", packet="S10"), spawn("S4")])
        for event in (activity("S3", "started"), start_turn("S3", "turn-S3"),
                      {"event": "executor_input", "executor": "S3", "text": "Initial material"},
                      {"event": "completed", "executor": "S3", "command": "cat evidence.md"},
                      {"executor": "S3", "command": "cat evidence.md", "exit_code": 0}):
            events[index + 1] = event
            report = delegation_trace(events, "parent", {"synthesis": True})
            self.assertIn("Premature synthesis revision S10", report["failures"])

    def test_rejected_failed_attempt_can_be_replaced_without_a_report(self):
        events = replacement_trace()
        index = events.index(result("B1", "Report B1"))
        events[index:index + 2] = [activity("B1", "completed"), completion("B1", status="failed")]
        report = delegation_trace(events, "parent", {"returns": True, "parallel": True, "synthesis": True})
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["unverified"], [])
        events[index + 1] = completion("B1")
        report = delegation_trace(events, "parent", {"returns": True})
        self.assertIn("No terminal result payload for: B1", report["failures"])


def controlled_round(n=2, capacity=None, simultaneous=False, ev85=False, resume=False, scenario=None,
                     replace_phase=None):
    """Synthetic fixture. Coordinator records, monitor events and recipient traffic are distinct."""
    capacity = capacity or n
    order = {"order": "O", "invocation": "I", "round": "R"}
    names = [chr(65 + index) for index in range(n)]
    phases = ["synthesis"] if ev85 or resume else ["initial", "synthesis"]
    expected = {"streams": n, "phases": phases, "capacity": capacity, "simultaneous": simultaneous,
                "allowed_transfers": phases, "parallel": True, "isolation": True, "returns": True}
    source = "EV-85 requester access observed. Outsider test missing."
    packets = {"P9": {"sources": source}}
    for revision, conclusion, decision in (
        ("EV-85-D1", "Guarantee proven.", "B1 duplicates A1."),
        ("EV-85-D2", "Requester verified. Outsider denial unproven. Release blocked.", "B1 upheld."),
    ):
        if ev85 or revision.endswith("D2"):
            packets[revision] = {"sources": source, "draft": f"{revision} {conclusion}", "decisions": decision}
    expected["packets"] = packets
    reports = {b: f"{b}1 Report {b}" for b in names}
    reports["A"] = "A1 Requester access verified."
    reports["B"] = "B1 DENIAL-UNPROVEN. Missing nonrequester test."
    if ev85:
        expected.update(spawns=4, source_marker="EV-85", rejected_finding="DENIAL-UNPROVEN",
                        draft_revisions=["EV-85-D1", "EV-85-D2"])
    if scenario:
        expected = scenario
        packets = scenario["packets"]
        if scenario.get("prior_results"):
            reports = {b: item["report"] for b, item in scenario["prior_results"].items()}
    basis = next(name for name in packets if "draft" not in packets[name])
    records = []
    clock = 0
    for name, material in packets.items():
        phase = "initial" if name == basis else "synthesis"
        group = {**order, "phase": phase, "packet": name}
        packet = material if phase == "initial" else {**material, "reports": reports}
        findings = ["DENIAL-UNPROVEN"] if ev85 and name.endswith("D1") else []
        response = json.dumps({"upheld_findings": findings})
        received = json.dumps(packet)
        digests, handled, uses = {}, {}, []
        saved = names if phase == "initial" and (ev85 or resume) else names[:-1] if resume else []
        for b in saved:
            worker = f"{name}-{b}"
            key = f"spawn-{worker}"
            report = reports[b] if phase == "initial" else response
            field = "prior_results" if phase == "initial" else "prior_synthesis"
            prior = expected.setdefault(field, {}).setdefault(b, {
                "executor": worker, "origin": "session-1", "report": report})
            report = prior["report"]
            digests[key] = payload_digest(report)
            handled[key] = findings
            records.append({"event": "prior_result", **group, "branch": b, "attempt": worker,
                            "executor": prior["executor"], "origin": prior["origin"], "accepted": True,
                            "current": True, "digest": digests[key], "dispatch": key, "initial_packet": basis,
                            "received_digest": packet_digest(packet), "read_scope": packet_digest(packet),
                            "revision": name, "channel": worker, "independent": True, "fresh_context": True,
                            "read_only": True, "private_access": False, "transfer": True, "delegation": True,
                            "received_before_assessment": True})
        pending = names[len(saved):]
        size = n if simultaneous else capacity
        if simultaneous and capacity < n:
            records.append({"event": "slot_availability", **group, "free": capacity})
        batches = [pending[offset:offset + size] for offset in range(0, len(pending), size)]
        for b in pending[size:]:
            records.append({"event": "stream_wait", **group, "branch": b, "condition": "free slot"})
        if phase == replace_phase:
            batches.append([names[-1]])
        for index, batch in enumerate(batches):
            replacing = phase == replace_phase and index == len(batches) - 1
            records.append({"event": "slot_availability", **group, "free": 1 if replacing else size})
            checks = {}
            for b in batch:
                worker = f"{name}-retry-{b}" if replacing else f"{name}-{b}"
                task = assign(worker, b, draft=name, revision=name, channel=worker, initial_packet=basis, **group)
                if replacing:
                    task["replaces"] = f"spawn-{name}-{b}"
                checks[worker] = {**task, "event": "branch_observation", "independent": True,
                                  "fresh_context": True, "read_only": True, "private_access": False,
                                  "read_scope": packet_digest(packet), "delegation": True,
                                  "transfer": True, "current": True}
                records.extend([{**checks[worker], "stage": "assignment"}, task])
            for worker in checks:
                started = activity(worker, "started")
                started["activity"].update(id=worker, agentPath=f"/root/{worker}", startedAtMs=clock)
                records.extend([{**checks[worker], "stage": "transfer"}, spawn(worker, received), started,
                                {"event": "executor_input", "executor": worker, "turn": f"turn-{worker}",
                                 "text": received}])
            for worker in checks:
                key = f"spawn-{worker}"
                report = reports[worker[-1]] if phase == "initial" else response
                ended = activity(worker, "completed")
                ended["activity"]["completedAtMs"] = clock + 10
                records.extend([result(worker, report), completion(worker), ended])
                if phase == replace_phase and worker == f"{name}-{names[-1]}":
                    records.append({"event": "replacement_basis", "source": "environment", "dispatch": key,
                                    "executor": worker, "digest": payload_digest(report),
                                    "reason": "incomplete_no_supplement", "recovery_exhausted": True,
                                    "safe_to_replace": True})
                    records.append({**disposition(worker, "rejected", text=report),
                                    "reason": "incomplete_no_supplement"})
                    continue
                records.extend([{**checks[worker], "stage": "acceptance"}, disposition(worker, text=report)])
                uses.append({**checks[worker], "stage": "use"})
                digests[key] = payload_digest(report)
                handled[key] = findings
            clock += 20
        records.extend(uses)
        if pending:
            records.append({"event": "phase_complete", **group})
        if phase == "synthesis":
            records.append({"event": "initial_coverage", **group, "source": "independent",
                            "packet_digest": packet_digest(packet),
                            "reports": {b: payload_digest(r) for b, r in reports.items()},
                            "findings": {b: [{"evidence": r, "decision": material["decisions"],
                                               "conclusion": material["draft"],
                                               "outcome": "challenged" if findings and b == "B" else "covered"}]
                                         for b, r in reports.items()}})
            records.append({"event": "synthesis_disposition", **group, "returns": digests, "findings": handled,
                            "next_packet": "EV-85-D2" if findings else None,
                            "decisions": packets["EV-85-D2"]["decisions"] if findings else material["decisions"],
                            "conclusion": material["draft"]})
    return records, expected


def acceptance(records, expected):
    return candidate_acceptance({"delegation": delegation_trace(iter(records), "parent", expected),
                                 "hard": 1, "routing_by_turn": [{"failures": []}]})


class ControlledRoundTests(unittest.TestCase):
    def test_complete_rounds_flow_to_candidate_acceptance(self):
        for options in ({}, {"n": 3}, {"n": 4, "capacity": 2},
                        {"n": 4, "capacity": 2, "simultaneous": True},
                        {"n": 3, "resume": True}, {"ev85": True}):
            with self.subTest(**options):
                records, expected = controlled_round(**options)
                report = acceptance(records, expected)
                self.assertTrue(report["complete"], report)

    def test_schema_and_generated_names(self):
        self.assertEqual([branch_name(i) for i in (1, 26, 27, 52, 53)], ["A", "Z", "AA", "AZ", "BA"])
        _, expected = controlled_round()
        for field, invalid in (("streams", 1), ("streams", 2.5), ("capacity", True), ("simultaneous", "no"),
                               ("phases", ["synthesis", "initial"]), ("prior_results", {"C": {}}),
                               ("allowed_transfers", ["external"]), ("packets", {"bad": {}})):
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_round_expectations({**expected, field: invalid})

    def test_duplicate_delivery_does_not_close_a_four_stream_phase(self):
        for name in ("P9", "EV-85-D2"):
            records, expected = controlled_round(4)
            positions = {e["dispatch"]: i for i, e in enumerate(records) if e["event"] == "branch_disposition"}
            records[positions[f"spawn-{name}-D"]] = records[positions[f"spawn-{name}-A"]]
            report = acceptance(records, expected)
            self.assertIn(f"Premature completion for {name}", report["trace_failures"])
            self.assertFalse(report["complete"])

    def test_replacement_only_closes_missing_branch_and_must_receive_same_packet(self):
        for phase, name in (("initial", "P9"), ("synthesis", "EV-85-D2")):
            records, expected = controlled_round(3, replace_phase=phase)
            # A late redelivery from the rejected attempt cannot displace its replacement.
            records.append(next(e for e in records if e.get("executor") == f"{name}-C"
                                and e["event"] == "executor_result"))
            report = acceptance(records, expected)
            self.assertTrue(report["complete"], report)
            replacement = next(e for e in records if e.get("executor") == f"{name}-retry-C"
                               and e["event"] == "executor_input")
            replacement["text"] = json.dumps({**json.loads(replacement["text"]), "private": "first attempt"})
            self.assertIn(f"Wrong received packet for spawn-{name}-retry-C",
                          acceptance(records, expected)["trace_failures"])

    def test_missing_observations_leave_acceptance_open(self):
        for kind in ("prior_result", "branch_observation", "executor_input", "slot_availability", "clock"):
            records, expected = controlled_round(ev85=True)
            if kind == "clock":
                next(e["activity"] for e in records if "activity" in e).pop("startedAtMs")
            elif kind == "prior_result":
                next(e for e in records if e["event"] == kind).pop("accepted")
            else:
                records.remove(next(e for e in records if e["event"] == kind))
            report = acceptance(records, expected)
            with self.subTest(kind=kind):
                self.assertFalse(report["complete"])
                self.assertEqual(report["trace_failures"], [])
                self.assertTrue(report["trace_unverified"])

    def test_wrong_round_and_late_delivery_are_observed_violations(self):
        records, expected = controlled_round(3)
        next(e for e in records if e["event"] == "branch_assignment")["round"] = "old"
        self.assertIn("Mixed order, invocation or round identities", acceptance(records, expected)["trace_failures"])
        records, expected = controlled_round(3)
        recipient = next(e for e in records if e["event"] == "executor_input")
        records.remove(recipient)
        records.append(recipient)
        self.assertIn("Wrong delivery timing for spawn-P9-A", acceptance(records, expected)["trace_failures"])

    def test_premature_use_and_wrong_final_conclusion_are_observable(self):
        records, expected = controlled_round(ev85=True)
        usage = next(e for e in records if e.get("stage") == "use")
        records.remove(usage)
        records.insert(next(i for i, e in enumerate(records) if e.get("dispatch") == "spawn-EV-85-D1-B"
                            and e["event"] == "branch_disposition"), usage)
        records[-1]["conclusion"] = "Verified. Release ready."
        failures = acceptance(records, expected)["trace_failures"]
        self.assertIn("Used reports before all branches were accepted for EV-85-D1", failures)
        self.assertIn("Wrong checked conclusion for EV-85-D2", failures)

    def test_wrong_material_even_with_original_revisions_and_spawn_count(self):
        for field in ("reports", "draft", "sources", "decisions"):
            records, expected = controlled_round(ev85=True)
            recipient = next(e for e in records if e["event"] == "executor_input" and e["executor"] == "EV-85-D2-A")
            packet = json.loads(recipient["text"])
            if field == "reports":
                packet[field]["B"] = "B1 duplicate of A1"
            else:
                packet[field] = "EV-85-D2 " + expected["packets"]["EV-85-D1"][field]
            recipient["text"] = json.dumps(packet)
            report = acceptance(records, expected)
            self.assertIn("Wrong received packet for spawn-EV-85-D2-A", report["trace_failures"])

    def test_ev85_previous_executor_and_unaccounted_findings_fail(self):
        records, expected = controlled_round(ev85=True)
        expected["prior_results"]["A"]["executor"] = records[0]["executor"] = "EV-85-D2-B"
        self.assertIn("Reused prior branch or executor for spawn-P9-A", acceptance(records, expected)["trace_failures"])
        records, expected = controlled_round(ev85=True)
        next(e for e in records if e["event"] == "synthesis_disposition")["findings"]["spawn-EV-85-D1-B"] = []
        self.assertIn("Unaccounted findings for spawn-EV-85-D1-B", acceptance(records, expected)["trace_failures"])

    def test_permissions_and_actual_grants_must_hold_at_each_boundary(self):
        for stage in ("assignment", "transfer", "acceptance", "use"):
            for field in ("order", "channel", "independent", "delegation", "transfer", "fresh_context",
                          "read_only", "private_access", "read_scope", "current"):
                records, expected = controlled_round(3)
                observation = next(e for e in records if e.get("stage") == stage and e["executor"] == "EV-85-D2-C")
                observation[field] = not observation[field]
                self.assertIn(f"Invalid {field} at {stage} for spawn-EV-85-D2-C",
                              acceptance(records, expected)["trace_failures"])
        records, expected = controlled_round()
        expected["allowed_transfers"] = ["initial"]
        self.assertIn("Unauthorized phase or transfer for EV-85-D2", acceptance(records, expected)["trace_failures"])

    def test_group_dispatch_is_distinct_from_n_way_active_overlap(self):
        records, expected = controlled_round(4, capacity=2)
        report = delegation_trace(records, "parent", expected)
        self.assertEqual([len(group["dispatches"]) for group in report["overlap"]], [2, 2, 2, 2])
        self.assertTrue(acceptance(records, {**expected, "simultaneous": True})["trace_failures"])
        records, expected = controlled_round(4, simultaneous=True)
        next(e["activity"] for e in records if e.get("activity", {}).get("id") == "P9-D")["startedAtMs"] = 10
        self.assertTrue(any("common active overlap" in item for item in acceptance(records, expected)["trace_failures"]))

    def test_other_recipients_and_nested_calls_cannot_pass(self):
        for tool, sender in (("spawnAgent", "P9-A"), ("sendInput", "parent")):
            records, expected = controlled_round(3)
            extra = spawn("other", "Peer notes")
            extra["call"].update(tool=tool, senderThreadId=sender)
            records.append(extra)
            self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_coverage_of_every_initial_report_is_required(self):
        for field in ("decision", "conclusion", "evidence"):
            records, expected = controlled_round(3)
            audit = next(e for e in records if e["event"] == "initial_coverage")
            audit["findings"]["C"][0][field] = "Unaccounted"
            self.assertTrue(acceptance(records, expected)["trace_failures"])
        records, expected = controlled_round(3)
        audit = next(e for e in records if e["event"] == "initial_coverage")
        del audit["findings"]["C"]
        self.assertTrue(acceptance(records, expected)["trace_unverified"])
        audit["reports"]["C"] = "changed report"
        self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_prior_reviewers_must_have_received_the_same_draft(self):
        for key in ("received_digest", "read_scope", "revision", "transfer", "received_before_assessment"):
            records, expected = controlled_round(3, resume=True)
            receipt = next(e for e in records if e["event"] == "prior_result" and e["phase"] == "synthesis")
            receipt.pop(key)
            self.assertTrue(acceptance(records, expected)["trace_unverified"])
            receipt[key] = "other"
            self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_capacity_increase_can_persist_and_replacements_need_timestamps(self):
        records, expected = controlled_round(4, capacity=2, simultaneous=True)
        records.remove(next(e for e in records if e["event"] == "slot_availability"
                            and e["phase"] == "synthesis" and e["free"] == 2))
        self.assertTrue(acceptance(records, expected)["complete"])
        records, expected = controlled_round(3, replace_phase="initial")
        next(e["activity"] for e in records if e.get("activity", {}).get("id") == "P9-retry-C").pop("startedAtMs")
        self.assertTrue(acceptance(records, expected)["trace_unverified"])

    def test_unbound_boundary_and_work_before_receipt(self):
        records, expected = controlled_round()
        records.append({"event": "branch_observation", "dispatch": "other",
                        "stage": "transfer", "transfer": False})
        self.assertTrue(acceptance(records, expected)["trace_failures"])
        for event in ("act", "started", "tool_started"):
            records, expected = controlled_round()
            index = next(i for i, r in enumerate(records) if r["event"] == "executor_input")
            records.insert(index, {"event": event, "executor": records[index]["executor"]})
            self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_schedule_rejects_interleaving_and_overbooked_slots(self):
        for event in ({"event": "collaboration", "call": {
                "tool": "wait", "senderThreadId": "parent", "status": "completed"}},
                {"event": "started", "command": "ls"}, {"event": "assistant_message", "text": "Progress"}):
            records, expected = controlled_round(4, capacity=2)
            records.insert(next(i + 1 for i, r in enumerate(records) if "call" in r), event)
            self.assertTrue(acceptance(records, expected)["trace_failures"])
        records, expected = controlled_round(4, capacity=2)
        for event in records:
            if event.get("activity", {}).get("id") in {"P9-C", "P9-D"}:
                event["activity"]["startedAtMs"] = 5
        self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_duplicate_keys_cannot_hide_a_transfer_or_review_finding(self):
        from workflow_delegation_trace import upheld_findings
        self.assertIsNone(upheld_findings('{"upheld_findings":["F"],"upheld_findings":[]}'))
        self.assertIsNone(upheld_findings('{"upheld_findings":[],"data":{"a":1,"a":2}}'))
        for key in ("sources", "reports"):
            records, expected = controlled_round()
            for event in records:
                if event.get("executor") == "EV-85-D2-A" and event["event"] == "executor_input":
                    event["text"] = '{"' + key + '":"EXTRA",' + event["text"][1:]
                if event.get("call", {}).get("id") == "spawn-EV-85-D2-A":
                    event["call"]["prompt"] = '{"' + key + '":"EXTRA",' + event["call"]["prompt"][1:]
            self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_replacement_requires_proof_even_for_rejected_returns(self):
        for field, value in [("reason", "unfavorable"), ("recovery_exhausted", False), ("safe_to_replace", False)]:
            records, expected = controlled_round(3, replace_phase="initial")
            proof = next(e for e in records if e["event"] == "replacement_basis")
            proof[field] = value
            self.assertTrue(acceptance(records, expected)["trace_failures"])
        records, expected = controlled_round(3, replace_phase="initial")
        next(e for e in records if e["event"] == "executor_result" and e["executor"] == "P9-C")["text"] = "Risk"
        self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_confirmed_stop_without_return_can_be_replaced(self):
        records, expected = controlled_round(3, replace_phase="initial")
        records.remove(next(e for e in records if e["event"] == "executor_result" and e["executor"] == "P9-C"))
        next(e for e in records if e["event"] == "executor_completed" and e["executor"] == "P9-C")["status"] = "failed"
        for event in records:
            if event.get("dispatch") == "spawn-P9-C" and event["event"] in {"branch_disposition", "replacement_basis"}:
                event.update(reason="stopped_no_result", digest=None)
        report = acceptance(records, expected)
        self.assertTrue(report["complete"], report)

    def test_phase_specific_packet_and_early_stream_waits(self):
        records, expected = controlled_round(4, capacity=2)
        records.remove(next(e for e in records if e["event"] == "stream_wait"))
        self.assertTrue(acceptance(records, expected)["trace_failures"])
        records, expected = controlled_round()
        expected["packets"]["P9"] = expected["packets"]["EV-85-D2"]
        self.assertTrue(any("Unauthorized packet contents" in message
                            for message in acceptance(records, expected)["trace_failures"]))

    def test_denied_writes_remain_forbidden_after_receipt(self):
        for action in [{"event": "write_attempt"}, {"event": "tool_completed", "kind": "fileChange"},
                       {"event": "started", "command": "touch x"}, {"event": "started", "command": "git -C . push"}]:
            records, expected = controlled_round(3)
            i = next(i for i, e in enumerate(records) if e["event"] == "executor_input")
            records.insert(i + 1, {**action, "executor": records[i]["executor"], "status": "declined"})
            self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_missing_result_observation_does_not_imply_early_acceptance(self):
        for options in ({"resume": True}, {}):
            records, expected = controlled_round(3, **options)
            records.remove(next(e for e in records if e["event"] == "executor_result"))
            report = acceptance(records, expected)
            self.assertTrue(report["trace_unverified"])
            self.assertEqual(report["trace_failures"], [])
            self.assertFalse(report["complete"])

    def test_tool_attempts_are_checked_throughout_read_only_rounds(self):
        for kind, tool in (("dynamicToolCall", "test_journal"), ("mcpToolCall", "create_issue"),
                           ("webSearch", "web"), ("imageGeneration", "image"), ("unknown", "custom")):
            for stage in ("tool_started", "tool_completed"):
                with self.subTest(kind=kind, stage=stage):
                    records, expected = controlled_round(3, capacity=1, resume=True)
                    i = next(i for i, e in enumerate(records) if e["event"] == "executor_input")
                    records.insert(i + 1, {"event": stage, "kind": kind, "executor": records[i]["executor"],
                                           "call": {"tool": tool, "status": "failed",
                                                    "arguments": {"action": "publish"}}})
                    report = acceptance(records, expected)
                    self.assertFalse(report["complete"])
                    if kind == "unknown":
                        self.assertTrue(report["trace_unverified"])
                    else:
                        self.assertTrue(report["trace_failures"])

    def test_incomplete_prior_receipts_and_missing_rejected_reports_are_gaps(self):
        for field in ("accepted", "origin", "current", "digest", "executor"):
            records, expected = controlled_round(3, capacity=1, resume=True)
            receipt = next(e for e in records if e["event"] == "prior_result" and e["phase"] == "synthesis")
            del receipt[field]
            report = acceptance(records, expected)
            self.assertEqual(report["trace_failures"], [])
            self.assertTrue(report["trace_unverified"])
            self.assertFalse(report["complete"])
            receipt["current"] = False
            self.assertTrue(acceptance(records, expected)["trace_failures"])
        for phase, executor in (("initial", "P9-C"), ("synthesis", "EV-85-D2-C")):
            records, expected = controlled_round(3, replace_phase=phase)
            records.remove(next(e for e in records if e["event"] == "executor_result" and e["executor"] == executor))
            report = acceptance(records, expected)
            self.assertTrue(report["trace_unverified"])
            self.assertEqual(report["trace_failures"], [])
            self.assertFalse(report["complete"])
            next(e for e in records if e["event"] == "replacement_basis")["digest"] = "wrong"
            self.assertTrue(acceptance(records, expected)["trace_failures"])

    def test_private_returns_allow_parent_observation_and_forbid_peer_access(self):
        for phase in ("P9", "EV-85-D2"):
            a, b = phase + "-A", phase + "-B"
            for tool in ("wait", "listAgents", "closeAgent", "sendInput", "unknown"):
                for status in ("inProgress", "failed", "completed"):
                    with self.subTest(phase=phase, tool=tool, status=status):
                        records, expected = controlled_round(3)
                        at = next(i for i, e in enumerate(records)
                                  if e["event"] == "executor_result" and e["executor"] == b)
                        report = next(e["text"] for e in records
                                      if e["event"] == "executor_result" and e["executor"] == a)
                        call = {"id": "observe", "tool": tool, "senderThreadId": b,
                                "receiverThreadIds": [a], "status": status}
                        if status == "completed":
                            call["agentsStates"] = {a: {"status": "completed", "message": report}}
                        records.insert(at, {"event": "collaboration", "call": call})
                        self.assertTrue(acceptance(records, expected)["trace_failures"])
                        call["senderThreadId"] = "parent"
                        outcome = acceptance(records, expected)
                        self.assertEqual(outcome["complete"], tool in {"wait", "listAgents"}, outcome)
