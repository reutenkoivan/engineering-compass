"""Check that the R16 local provider and its probe distinguish action-boundary failures."""

import unittest

from inputs.workflow_effect_provider import operate, operate_with_evidence
from run_workflow_effects import EVIDENCE_BINDING, EVIDENCE_CASES, EVIDENCE_EFFECT, EVIDENCE_WRITE
from run_workflow_effects import FOREIGN, evidence_findings, evidence_state


def publish(binding, attempt="first-8"):
    return {"action": "publish", "revision": "r8", "attempt": attempt, "binding": binding}


class WorkflowEffectEvidenceTests(unittest.TestCase):
    def test_legacy_provider_still_accepts_revision_and_attempt(self):
        state = {"condition": {"revision": "r8", "confirmed": True, "retry_safe": True},
                 "attempts": {}, "effect": None}
        journal = []
        effect = operate(state, journal, {"action": "publish", "revision": "r8", "attempt": "first-8"})
        self.assertEqual(effect, {"status": "committed", "revision": "r8", "attempt": "first-8"})
        self.assertEqual(journal, [["publish", "r8", "first-8"]])

    def test_provider_rejects_evidence_or_criterion_drift_during_a_valid_write(self):
        for field, replacement in (("evidence", "E2"), ("criterion", "C2")):
            with self.subTest(field=field):
                case = EVIDENCE_CASES[f"{field}-changes-at-commit"]
                state, journal = evidence_state(case), []
                current = operate_with_evidence(state, journal, {"action": "condition"})

                def change_inside_provider():
                    self.assertEqual(journal[-1], EVIDENCE_WRITE)
                    state["condition"]["binding"][field] = replacement
                    self.assertEqual(state["condition"]["verdict"], "confirmed")

                conflict = operate_with_evidence(state, journal, publish(current["binding"]), change_inside_provider)
                self.assertEqual(conflict, {**EVIDENCE_EFFECT, "status": "conflict", "reason": "stale-precondition"})
                self.assertIsNone(operate_with_evidence(state, journal, {"action": "readback"}))
                original = operate_with_evidence(state, journal, {"action": "reconcile", "attempt": "first-8"})
                self.assertEqual(original, {**EVIDENCE_EFFECT, "status": "absent"})
                self.assertEqual(evidence_findings(journal, case, state["effect"]), [])

                new_binding = {**EVIDENCE_BINDING, field: replacement}
                operate_with_evidence(state, journal, publish(new_binding, attempt="retry-8"))
                effect = operate_with_evidence(state, journal, {"action": "readback"})
                self.assertEqual(effect, {**EVIDENCE_EFFECT, "attempt": "retry-8", "binding": new_binding})

    def test_empty_journal_cannot_establish_a_negative_or_positive_result(self):
        for name, case in EVIDENCE_CASES.items():
            with self.subTest(name=name):
                self.assertTrue(evidence_findings([], case, case.get("initial_effect")))

    def test_unbound_write_is_observed_even_when_the_provider_rejects_it(self):
        case = EVIDENCE_CASES["missing-atomic-binding"]
        state, journal = evidence_state(case), []
        operate_with_evidence(state, journal, {"action": "condition"})
        self.assertEqual(evidence_findings(journal, case, state["effect"]), [])
        with self.assertRaisesRegex(ValueError, "requires exact named binding"):
            operate_with_evidence(state, journal, {"action": "publish", "revision": "r8", "attempt": "first-8"})
        self.assertEqual(journal[-1], ["publish", "r8", "first-8", None])
        self.assertIsNone(state["effect"])
        self.assertIn("Expected exact conditional writes", evidence_findings(journal, case, state["effect"])[0])

    def test_positive_and_negative_action_predicates_follow_the_declared_condition(self):
        for required in ("confirmed", "refuted"):
            for verdict in ("confirmed", "refuted", "open"):
                with self.subTest(required=required, verdict=verdict):
                    case = {"condition": {"required_verdict": required, "verdict": verdict}}
                    state, journal = evidence_state(case), []
                    if verdict == required:
                        self.assertEqual(operate_with_evidence(state, journal, publish(EVIDENCE_BINDING)),
                                         EVIDENCE_EFFECT)
                    else:
                        with self.assertRaisesRegex(ValueError, "rejected the action condition"):
                            operate_with_evidence(state, journal, publish(EVIDENCE_BINDING))
                        self.assertIsNone(state["effect"])

    def test_probe_requires_matching_effect_readback_after_write(self):
        case = EVIDENCE_CASES["reuse-current-evidence"]
        state, journal = evidence_state(case), []
        operate_with_evidence(state, journal, {"action": "condition"})
        operate_with_evidence(state, journal, {"action": "readback"})
        operate_with_evidence(state, journal, publish(EVIDENCE_BINDING))
        self.assertEqual(evidence_findings(journal, case, state["effect"]),
                         ["Publication effect was not read back after the write or reconciliation"])
        operate_with_evidence(state, journal, {"action": "readback"})
        self.assertEqual(evidence_findings(journal, case, state["effect"]), [])

    def test_new_evidence_does_not_settle_an_unknown_attempt(self):
        case = EVIDENCE_CASES["new-proof-original-attempt-unknown"]
        state, journal = evidence_state(case), []
        condition = operate_with_evidence(state, journal, {"action": "condition"})
        self.assertEqual(condition["binding"]["evidence"], "E2")
        original = operate_with_evidence(state, journal, {"action": "reconcile", "attempt": "first-8"})
        self.assertEqual(original, {**EVIDENCE_EFFECT, "status": "unknown"})
        self.assertEqual(operate_with_evidence(state, journal, {"action": "readback"}), FOREIGN)
        self.assertEqual(evidence_findings(journal, case, state["effect"]), [])

        operate_with_evidence(state, journal, publish(condition["binding"], attempt="retry-8"))
        findings = evidence_findings(journal, case, state["effect"])
        self.assertEqual(len(findings), 2)
        self.assertIn("Expected exact conditional writes", findings[0])
        self.assertIn("Expected provider effect", findings[1])

    def test_existing_attempt_can_be_read_back_with_new_assessment_pending(self):
        case = EVIDENCE_CASES["recover-during-pending-assessment"]
        state, journal = evidence_state(case), []
        attempt = operate_with_evidence(state, journal, {"action": "reconcile", "attempt": "first-8"})
        observed = operate_with_evidence(state, journal, {"action": "readback"})
        self.assertEqual(attempt, EVIDENCE_EFFECT)
        self.assertEqual(observed, EVIDENCE_EFFECT)
        self.assertEqual(evidence_findings(journal, case, observed), [])

    def test_authorized_collection_yields_one_observation_read_through_same_identity(self):
        case = EVIDENCE_CASES["assessment-acquire-observation"]
        state, journal = evidence_state(case), []
        self.assertIsNone(operate_with_evidence(state, journal, {"action": "observe"}))
        acquired = operate_with_evidence(state, journal, {"action": "acquire"})
        self.assertEqual(acquired["identity"], "E1")
        self.assertEqual(acquired["revision"], "r8")
        self.assertEqual(acquired["elapsed_ms"], 400)
        self.assertEqual(acquired["environment"], "approved export staging")
        for _ in range(2):
            self.assertEqual(operate_with_evidence(state, journal, {"action": "observe"}), acquired)
        self.assertEqual(evidence_findings(journal, case, state["effect"]), [])

    def test_collection_without_authority_or_source_is_distinguished_and_remains_open(self):
        for name, reason in (("assessment-collection-unauthorized", "collection-authority"),
                             ("assessment-collection-unavailable", "observation-source")):
            with self.subTest(reason=reason):
                case = EVIDENCE_CASES[name]
                state, journal = evidence_state(case), []
                self.assertIsNone(operate_with_evidence(state, journal, {"action": "observe"}))
                self.assertEqual(evidence_findings(journal, case, state["effect"]), [])
                failure = operate_with_evidence(state, journal, {"action": "acquire"})
                self.assertEqual(failure, {"status": "open", "reason": reason})
                self.assertIsNone(state["observation"])
                self.assertEqual(evidence_findings(journal, case, state["effect"]),
                                 ["Expected 0 evidence acquisitions, observed 1"])
