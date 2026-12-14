"""Verify what the delegation replay trace can distinguish."""

import unittest

from workflow_delegation_trace import delegation_trace, payload_digest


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
