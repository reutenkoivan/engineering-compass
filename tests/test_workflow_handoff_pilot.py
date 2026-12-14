"""Keep transport evidence separate from the consumer's verdict."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from run_workflow_handoff_pilot import MODES, handoff_findings, evidence_assignment, sample, sample_input, summarize


class HandoffTests(unittest.TestCase):
    packet = {"probe": "evidence/csv-probe-r1.tsv", "revision": "r1",
              "inline_limit_seconds": None, "queued_limit_seconds": 0.2}

    def test_raw_return_requires_the_path_revision_and_explicit_missing_measurement(self):
        raw = json.dumps(self.packet)
        self.assertFalse(handoff_findings(raw, None, "input\n" + raw, []))
        for key in self.packet:
            partial = json.dumps({k: v for k, v in self.packet.items() if k != key})
            self.assertTrue(handoff_findings(partial, None, partial, []))
        self.assertTrue(handoff_findings(raw, None, "different", []))
        self.assertTrue(handoff_findings(raw, None, raw, [{"command": "cat evidence/csv-probe-r1.tsv"}]))

    def test_correct_decision_cannot_repair_an_incomplete_handoff(self):
        raw = json.dumps({"queued_limit_seconds": 0.2})
        verdict = json.dumps({"direction": "undetermined", "inline_limit_seconds": None,
                              "queued_limit_seconds": 0.2, "recovery_unknown": True})
        seen = []

        def respond(session, prompt):
            seen.append(list(root.rglob("*.tsv")))
            return {"calls": []}, [raw if len(seen) == 1 else verdict]

        with TemporaryDirectory() as directory, patch("run_workflow_handoff_pilot.CodexSession"), \
                patch("run_workflow_handoff_pilot.turn", side_effect=respond):
            root = Path(directory)
            args = SimpleNamespace(candidate=Path(__file__).resolve().parents[1] / "skills/engineering-compass",
                                   model="fixture", codex="fixture")
            record = sample(args, root, MODES[2], "missing", None)
        self.assertEqual([len(paths) for paths in seen], [1, 0])
        self.assertTrue(record["consumer_input"].endswith(raw))
        self.assertTrue(record["decision_passed"])
        self.assertTrue(record["handoff_findings"])
        self.assertFalse(record["passed"])

    def test_cost_uses_only_common_passing_groups_and_comparable_metrics(self):
        samples = []
        for repeat in range(3):
            for mode in MODES:
                peak = None if repeat == 1 and mode == MODES[1] else [11]
                samples.append({"mode": mode, "repeat": repeat, "variant": "missing",
                                "main": {"input_tokens": [15, 17, 500][repeat],
                                         "model_call_input_tokens": peak},
                                "expert": None, "elapsed_seconds": 2,
                                "passed": not (repeat == 2 and mode == MODES[2])})
        summary = summarize(samples)
        for mode in MODES:
            self.assertEqual(summary[mode]["median_total_input"], 16)
            self.assertEqual(summary[mode]["matched_successes"], 2)
            self.assertEqual(summary[mode]["measured_peaks"], 1)
            self.assertEqual(summary[mode]["missing_peak_groups"], 1)
        self.assertEqual(summary[MODES[2]]["failed_or_missing"], 1)

    def test_nested_usage_is_counted_once_and_absent_telemetry_stays_unknown(self):
        calls = [{"event": "token_usage", "executor": "child", "input_tokens_total": n}
                 for n in (200, 750, 750)]
        item = {"main": {"input_tokens": 20, "calls": calls}, "expert": {"input_tokens": 11}}
        self.assertEqual(sample_input(item), 781)
        calls.append({"event": "executor_started", "executor": "missing"})
        self.assertIsNone(sample_input(item))
        self.assertIsNone(sample_input({"main": {"input_tokens": 0}}))

    def test_control_uses_the_same_assignment_and_leaves_routing_intact(self):
        from run_workflow_handoff_pilot import PROFILE_CONTROL

        with TemporaryDirectory() as directory:
            root = Path(directory)
            for owner in ("workflow.md", "workflow/coordinator/execution.md"):
                (root / owner).parent.mkdir(parents=True, exist_ok=True)
                (root / owner).write_text("Approval and isolation policy")
            direct = evidence_assignment(MODES[2], root)
            profile = root / "workflow/agents/testing-evidence.md"
            self.assertFalse(profile.exists())
            pointer = evidence_assignment(PROFILE_CONTROL, root)
            self.assertIn(profile.relative_to(root).as_posix(), pointer)
            self.assertEqual(profile.read_text().strip(), direct)
            for owner in ("workflow.md", "workflow/coordinator/execution.md"):
                self.assertEqual((root / owner).read_text(), "Approval and isolation policy")
