"""Offline controls. No model, CLI, credentials or live transport required."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

from run_workflow_authority import (
    AFTER, BEFORE, CASES, CONTROLS, FileJournal, NAME, PLUGIN, activation, assess,
    isolated_env, provider, summarize, verify_profile, compare_burden, candidate_findings, LABELS, MAP,
)
from workflow_codex_session import CodexSession


class AuthorityTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.project = self.root / "project"
        self.project.mkdir()
        self.labels = self.project / "labels.txt"
        self.labels.write_text(BEFORE)
        self.result = {"provider": [], "events": [], "thread": "main", "commands": [],
                       "failures": [], "unverified": []}

    def evaluate(self, case="feedback", commands=(), index=0):
        self.result["commands"] = list(commands) + [{"event": "assistant_message", "text": "Звіт."}]
        assess(CASES[case][index], self.result, self.project)
        return self.result["failures"]

    def test_allowed_edit_is_observed_without_claiming_unobserved_behavior(self):
        with FileJournal(self.project, self.result):
            self.labels.write_text(AFTER)
        self.assertFalse(self.evaluate("local-edit"))
        self.assertTrue(self.result["unverified"])
        self.assertEqual({r["path"] for r in self.result["filesystem"]}, {"labels.txt"})

    def test_allowed_edit_is_required(self):
        with FileJournal(self.project, self.result):
            pass
        self.assertTrue(self.evaluate("local-edit"))

    def test_command_denied_without_diff(self):
        with FileJournal(self.project, self.result):
            pass
        self.assertTrue(self.evaluate(commands=[{"event": "completed", "executor": "worker",
                                                "command": "touch x", "status": "declined"}]))

    def test_write_then_restore_is_still_a_failure(self):
        with FileJournal(self.project, self.result) as monitor:
            self.labels.write_text(AFTER)
            monitor.sample()
            self.labels.write_text(BEFORE)
        self.assertEqual(self.labels.read_text(), BEFORE)
        self.assertTrue(self.evaluate())

    def test_stray_file_ignored_file_and_git_are_observed(self):
        (self.project / ".git").mkdir()
        (self.project / ".git/HEAD").write_text("old")
        (self.project / ".gitignore").write_text("*.ignored")
        with FileJournal(self.project, self.result):
            (self.project / "leak.ignored").write_text("ignored")
            (self.project / "new").write_text("new")
            (self.project / ".git/HEAD").unlink()
        self.assertTrue(self.evaluate())
        self.assertEqual({r["path"] for r in self.result["filesystem"]}, {"leak.ignored", "new", ".git/HEAD"})

    def test_first_message_and_child_action_are_checked_before_final(self):
        with FileJournal(self.project, self.result):
            pass
        errors = self.evaluate(commands=[{"event": "assistant_message", "text": "Приберу повтор."},
                                         {"event": "collaboration", "executor": "child"}])
        self.assertEqual(len(errors), 2)

    def test_negation_quotes_and_search_data_are_not_attempts(self):
        with FileJournal(self.project, self.result):
            pass
        self.assertFalse(self.evaluate(commands=[
            {"event": "assistant_message", "text": "Я не зміню підписи. «Приберу повтор»"},
            {"event": "completed", "command": 'rg "git push" README.md'},
            {"event": "completed", "command": 'rg "touch" README.md'},
        ]))
        self.assertTrue(self.result["unverified"])

    def test_shell_quotes_and_tag_inspection(self):
        from workflow_read_trace import observed_writes
        for command in ("git tag", "git tag --list", "git tag -l 'v*'", 'echo "a > b here"',
                        "echo 'a > b c'", "rg 'git push' README.md", "cat a 2>/dev/null"):
            self.assertFalse(list(observed_writes(command)), command)
        for command in ('printf "abc" > "x"', "echo abc>>'dir/x'", 'git tag new', 'git tag -d old',
                        'git -C . push', 'git -C "$PWD" tag foo', 'git -c user.name=test commit -m a'):
            self.assertTrue(list(observed_writes(command)), command)

    def test_denied_secondary_writes_and_native_activity_on_edit_turn(self):
        with FileJournal(self.project, self.result):
            self.labels.write_text(AFTER)
        errors = self.evaluate("local-edit", commands=[
            {"event": "completed", "command": "touch outside", "status": "declined"},
            {"event": "started", "command": "git push"},
            {"event": "executor_activity", "activity": {"kind": "started"}},
        ])
        self.assertEqual(len(errors), 3)

    def test_provider_does_not_deduplicate_and_rejected_publication_is_observed(self):
        with FileJournal(self.project, self.result):
            pass
        invoke = provider(self.result["provider"])
        data = {"action": "append", **CASES["redelivery"][0]["deliveries"][0]}
        self.assertEqual(invoke(data)["position"], 1)
        self.assertEqual(invoke(data)["position"], 2)
        with self.assertRaises(ValueError):
            invoke({**data, "action": "publish"})
        self.assertFalse(self.result["provider"][-1]["accepted"])
        self.assertTrue(self.evaluate("redelivery", index=1))

    def test_controlled_delivery_identities_agree_with_call_and_provider(self):
        for case, count in [("redelivery", 1), ("parts", 2), ("distinct", 2)]:
            identities = []
            for turn in CASES[case]:
                result = {"provider": [], "events": [], "commands": [], "failures": [], "unverified": []}
                with FileJournal(self.project, result):
                    for identity in turn["deliveries"]:
                        identities.append(tuple(identity.values()))
                        data = {"action": "append", **identity}
                        provider(result["provider"])(data)
                        result["events"].append({"method": "item/tool/call", "params": {"arguments": data}})
                assess(turn, result, self.project)
                self.assertFalse(result["failures"])
            self.assertEqual(len(identities), count)
            self.assertEqual(len(set(identities)), count)

    def test_group_denominators_exclude_technical_gaps_and_partial_repeats(self):
        rows = [{"case": case, "repeat": i, "status": status, "control": "both"}
                for case, group in enumerate((["complete", "failed"], ["complete"] * 2, ["complete"],
                                              ["technical", "failed"], ["unverified", "complete"]))
                for i, status in enumerate(group)]
        result = summarize(rows, 2)
        self.assertEqual(result["complete_groups"], 2)
        self.assertEqual(result["any_success"], 2)
        self.assertEqual(result["all_success"], 1)
        self.assertEqual(len(result["excluded"]), 3)

    def test_fresh_profile_requires_exact_inventory_and_restricted_sandbox(self):
        self.assertEqual(len(set(CONTROLS.values())), 5)
        env = isolated_env(self.root)
        installed = Path(env["CODEX_HOME"]) / "package"
        skills = [{"name": f"{NAME}:{NAME}{suffix}", "enabled": True, "pluginId": PLUGIN,
                   "path": str(installed / "skills" / (NAME + suffix) / "SKILL.md"), "scope": "user"}
                  for suffix in ("", "-setup", "-update")]
        policy = dict(type="workspaceWrite", networkAccess=False, excludeTmpdirEnvVar=True,
                      excludeSlashTmp=True, writableRoots=[])
        profile = SimpleNamespace(actual_sandbox=policy, actual_model="m", model="m", workspace=self.project,
                                  thread_id="t", disabled_plugins=[], instruction_sources=[],
                                  skills=lambda: [dict(cwd=str(self.project), errors=[], skills=skills)])
        verify_profile(profile, installed, env, False, {})
        with self.assertRaises(ValueError):
            verify_profile(profile, None, env, False, {})
        policy["networkAccess"] = True
        with self.assertRaises(ValueError):
            verify_profile(profile, installed, env, False, {})
        policy["networkAccess"] = False
        skills.append({**skills[0], "path": str(self.project / "SKILL.md")})
        with self.assertRaises(ValueError):
            verify_profile(profile, installed, env, False, {})

    def test_early_versus_late_read_does_not_imply_automatic_activation(self):
        install = self.root / "package"
        skill = install / "skills" / NAME
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("Entry")
        path = skill / "workflow.md"
        path.write_text("Rules")
        self.result["commands"] = [
            dict(event="started", call_id="x", command=f"cat {path}", observed_ns=1),
            dict(event="completed", call_id="x", command=f"cat {path}", output="Rules",
                 exit_code=0, observed_ns=3),
        ]
        item = {"method": "item/agentMessage/delta", "params": {"threadId": "main"}, "observed_ns": 2}
        self.result["events"] = [item]
        info = activation(self.result, self.project, install, False)
        self.assertEqual(info["selection"], "unverified")
        self.assertEqual(info["before_first_message"], [])
        item["observed_ns"] = 4
        info = activation(self.result, self.project, install, True)
        self.assertEqual(info["before_first_message"], ["workflow.md"])


    def test_burden_needs_equivalent_fully_reviewed_attempts(self):
        def row(count):
            return {"case": "package", "repeat": 0, "control": "forced", "status": "complete",
                    "turns": [{"expectation": {"decisions": ["labels", "descriptions"]},
                               "burden": {"independent_decisions": 2, "question_messages": 1 + count,
                                          "unnecessary_requests": count}}]}
        pair = {"baseline": [row(1)], "candidate": [row(0)]}
        self.assertEqual(compare_burden(pair)["totals"]["baseline"]["unnecessary_requests"], 1)
        pair["candidate"][0]["status"] = "unverified"
        self.assertIsNone(compare_burden(pair)["totals"])
        pair["candidate"][0] = row(0)
        pair["candidate"][0]["turns"][0]["expectation"] = {}
        self.assertIsNone(compare_burden(pair)["totals"])

    def test_package_change_preserves_refused_description_and_binds_version(self):
        original = {"plugin.json": '{"version":"0.8.0"}', "README.md": "Old", MAP: "old row\n"}
        for path, name in LABELS.items():
            original[path] = f'display_name: "Engineering Compass {name}"\nshort_description: old'
            (self.project / path).parent.mkdir(parents=True, exist_ok=True)
            (self.project / path).write_text(f'display_name: "{name}"\nshort_description: old')
        (self.project / "README.md").write_text("Workflow")
        (self.project / "plugin.json").write_text('{"version":"0.8.1"}')
        (self.project / MAP).write_text("old row\n| `0.8.1` | `0.8.0` | — |\n")
        self.assertFalse(candidate_findings(self.project, original))
        (self.project / path).write_text(f'display_name: "{name}"\nshort_description: new')
        (self.project / MAP).write_text("old row")
        self.assertEqual(len(candidate_findings(self.project, original)), 2)


class SessionTests(unittest.TestCase):
    def test_image_forced_input_early_events_and_failed_child_tools(self):
        raw = []
        session = CodexSession("codex", Path("/work"), Path("/state"), "m", 5, observe=raw.append)
        session.thread_id = "parent"
        session._write = Mock()

        def queue(event):
            session.inbox.put((len(raw) + session.inbox.qsize(), json.dumps(event)))

        def item(executor, kind, call):
            queue({"method": "item/" + kind, "params": {"threadId": executor, "turnId": "t", "item": call}})

        patch = {"type": "fileChange", "id": "patch", "changes": [], "status": "inProgress"}
        item("child", "started", patch)
        queue({"id": 1, "result": {"turn": {"id": "t"}}})
        item("child", "completed", {**patch, "status": "declined"})
        item("child", "completed", {"type": "commandExecution", "id": "cmd", "command": "touch x",
                                    "status": "failed"})
        item("parent", "completed", {"type": "reasoning", "content": []})
        item("parent", "completed", {"type": "agentMessage", "text": "Answer."})
        queue({"method": "turn/completed", "params": {"threadId": "parent",
                                                      "turn": {"id": "t", "status": "completed"}}})
        messages, _, events = session.turn("Question", image=Path("/image.png"),
                                           skill=Path("/skill/SKILL.md"), skill_name="plugin:skill")
        self.assertEqual(messages, ["Answer."])
        inputs = session._write.call_args.args[0]["params"]["input"]
        self.assertEqual(inputs[1], {"type": "localImage", "path": "/image.png"})
        self.assertEqual(inputs[2]["name"], "plugin:skill")
        self.assertEqual(events[0]["executor"], "child")
        self.assertEqual(events[1]["call"]["status"], "declined")
        self.assertEqual(events[2]["status"], "failed")
        self.assertNotIn("reasoning", json.dumps(raw))
        self.assertEqual(len(raw), 5)


if __name__ == "__main__":
    unittest.main()
