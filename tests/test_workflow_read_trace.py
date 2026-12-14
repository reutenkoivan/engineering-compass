from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from workflow_read_trace import ORDERS, assess_reads, rule_reads, trace_reads


class WorkflowReadTraceTest(unittest.TestCase):
    def test_shell_reads_expand_selected_files_and_preserve_repeated_reads(self):
        files = [
            "rules/product.md", "rules/product/request-process.md",
            "rules/product/workflow-stages/architecture-review.md",
        ]
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            skill = workspace / ".agents/skills/engineering-compass"
            for name in files:
                path = skill / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            commands = [
                {"command": "/bin/zsh -lc 'cd .agents/skills/engineering-compass && cat rules/{product,product/request-process}.md'",
                 "exit_code": 0, "read_paths": [str(skill / "rules/product.md")]},
                {"command": "cat rules/product/*.md", "exit_code": 0, "cwd": str(skill)},
                {"command": "rg --files rules/product", "exit_code": 0, "cwd": str(skill)},
                {"command": "cat rules/product/workflow-stages/architecture-review.md", "exit_code": 1, "cwd": str(skill)},
            ]
            self.assertEqual(rule_reads(commands, workspace), [files[0], files[1], files[1]])

    def test_local_path_in_a_compound_read_still_requires_the_actual_output(self):
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            skill = workspace / ".agents/skills/engineering-compass"
            skill.mkdir(parents=True)
            entry = "workflow.md"
            text = "# Workflow\nAuthoritative content."
            (skill / entry).write_text(text)
            prefix = "d=.agents/skills/engineering-compass; "

            def trace(command, output=text, code=0):
                shell = "/bin/zsh -lc '" + command + "'"
                return trace_reads([{"command": shell, "exit_code": code, "output": output}], workspace, {})

            # The missing sibling makes cat exit 1 but the second file is complete.
            cmd = prefix + 'cat AGENTS.md "$d/workflow.md"'
            self.assertEqual(trace(cmd, code=1)["complete_reads"], [entry])
            self.assertEqual(trace(cmd, output="# Workflow", code=1)["complete_reads"], [])
            self.assertEqual(trace(prefix + 'cd "$d"; cat workflow.md')["complete_reads"], [entry])
            self.assertEqual(trace(prefix + 'cat "${d}/workflow.md"')["complete_reads"], [entry])
            for verb, rule in (("pwd", "ui"), ("/bin/ls", "documentation")):
                name = f"rules/{rule}.md"
                (skill / name).parent.mkdir(exist_ok=True)
                (skill / name).write_text("# " + rule)
                checked = trace(prefix + verb + f'; cat "$d/{name}"', "listing\n# " + rule)
                self.assertEqual(checked["complete_reads"], [name])
                self.assertTrue(assess_reads({"defer": [name]}, checked["references"], {}))
            other_rule = skill / "rules/code/modules.md"
            other_rule.parent.mkdir(parents=True)
            other_rule.write_text("# Modules")
            (skill / "rules/code.md").write_text("# Code")
            for sep in ("; ", " && ", "\n"):
                both = prefix + 'cat "$d/workflow.md"' + sep + 'cat "$d/rules/code/modules.md"'
                checked = trace(both, text + "\n# Modules")
                self.assertEqual(checked["complete_reads"], [entry, "rules/code/modules.md"])
                self.assertTrue(checked["order_findings"])
                self.assertTrue(assess_reads({"defer": ["rules/code/*"]}, checked["references"], {}))
            continued = 'cat "$d/workflow.md" ' + chr(92) + '\n  "$d/rules/code/modules.md"'
            self.assertEqual(trace(prefix + continued, text + "\n# Modules")["complete_reads"],
                             [entry, "rules/code/modules.md"])
            for loop in ('for f in rules/code/modules.md; do cat "$d/$f"; done',
                         'for f in "$d/rules/code/modules.md"; do cat "$f"; done'):
                checked = trace(prefix + 'cat "$d/workflow.md"; ' + loop, text + "\n# Modules")
                self.assertEqual(checked["complete_reads"], [entry, "rules/code/modules.md"])
                self.assertTrue(assess_reads({"defer": ["rules/code/*"]}, checked["references"], {}))
            for other in ('d=$(pwd); ', 'd=$HOME; ', prefix + 'd=other; ', prefix + 'd=$HOME; ', ''):
                self.assertEqual(trace(other + 'cat "$d/workflow.md"')["references"], [])

    def test_current_turn_can_reuse_a_previous_read_and_defer_a_new_rule(self):
        expectations = {"require": ["new.md"], "reuse": ["prior.md"], "defer": ["future/*.md"]}
        self.assertEqual(assess_reads(expectations, ["new.md"], {"prior.md"}), [])
        self.assertEqual(assess_reads(expectations, ["prior.md", "future/step.md"], {"prior.md"}), [
            "Required full read not verified: new.md",
            "Rule read again instead of reused: prior.md",
            "Rule targeted before its condition applied: future/step.md",
        ])

    def test_static_shell_loop_requires_complete_output_and_preserves_owner_order(self):
        owner = "rules/integrations.md"
        children = ["rules/integrations/effects.md", "rules/integrations/retries.md"]
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            skill = workspace / ".agents/skills/engineering-compass"
            texts = {name: f"# {name}\n\nRead this rule in full." for name in [owner, *children]}
            for name, content in texts.items():
                path = skill / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            loop = {
                "command": "/bin/zsh -lc 'for f in integrations/{effects,retries}; do "
                           'echo "$f"; cat .agents/skills/engineering-compass/rules/${f}.md; done\'',
                "exit_code": 0,
                "read_paths": [],
                "output": f"integrations/effects\n{texts[children[0]]}\nintegrations/retries\n# {children[1]}",
            }
            trace = trace_reads([loop], workspace, set())
            self.assertEqual(trace["references"], children)
            self.assertEqual(trace["complete_reads"], children[:1])
            self.assertEqual(trace["order_findings"], [
                f"Owning entry not read before child: {owner} → {child}" for child in children
            ])
            complete = {**loop, "output": "\n".join(texts[name] for name in children)}
            trace = trace_reads([complete], workspace, {owner})
            self.assertEqual(trace["complete_reads"], children)
            self.assertEqual(trace["order_findings"], [])

    def test_only_complete_tool_output_counts_and_parent_must_precede_child_command(self):
        owner = "rules/product.md"
        child = "rules/product/workflow-stages/architecture-review.md"
        owner_text = "# Product\n\nChoose the applicable stage."
        child_text = "# Architecture review\n\nReview the current complete plan."
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            skill = workspace / ".agents/skills/engineering-compass"
            for name, content in ((owner, owner_text), (child, child_text)):
                path = skill / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
            commands = [
                {"command": f"head -n 1 {owner}", "exit_code": 0, "output": "# Product", "cwd": str(skill)},
                {"command": f"cat {owner} {child}", "exit_code": 0,
                 "output": f"{owner_text}\n{child_text}", "cwd": str(skill)},
                {"command": f"cat {child} >/dev/null", "exit_code": 0, "output": "", "cwd": str(skill)},
                {"event": "context_compaction"},
            ]
            trace = trace_reads(commands, workspace, set())
            self.assertEqual(trace["references"], [owner, owner, child, child])
            self.assertEqual(trace["complete_reads"], [owner, child])
            self.assertEqual(trace["complete_read_bytes"], len((owner_text + child_text).encode("utf-8")))
            self.assertEqual(trace["order_findings"], [f"Owning entry not read before child: {owner} → {child}"])
            self.assertEqual(trace["available"], [])

    def test_once_detects_repeated_complete_reads(self):
        rule = "rules/behavior/scenarios.md"
        checks = {"once": ["rules/*.md"]}
        self.assertEqual(assess_reads(checks, [rule, rule], set(), [rule]), [])
        self.assertEqual(assess_reads(checks, [rule, rule], set(), [rule, rule]), [
            f"Complete rule read repeated in the same turn: {rule}",
        ])

    def test_ui_read_requires_its_workflow_owner(self):
        owner, ui = "workflow.md", "workflow/ui.md"
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            skill = workspace / ".agents/skills/engineering-compass"
            (skill / "workflow").mkdir(parents=True)
            (skill / owner).write_text("# Workflow", encoding="utf-8")
            (skill / ui).write_text("# Operator interface", encoding="utf-8")
            batch = {"command": f"cat {owner} {ui}", "exit_code": 0, "cwd": str(skill),
                     "output": "# Workflow\n# Operator interface"}
            trace = trace_reads([batch], workspace, set())
            self.assertEqual(trace["order_findings"], [
                f"Owning entry not read before child: {owner} → {ui}",
            ])
            read_ui = {**batch, "command": f"cat {ui}", "output": "# Operator interface"}
            trace = trace_reads([read_ui], workspace, {owner})
            self.assertEqual(trace["order_findings"], [])
            self.assertIn(ui, trace["available"])

    def test_rule_availability_and_compaction_are_scoped_to_the_recipient(self):
        owner, child = "rules/product.md", "rules/product/review-and-approval.md"
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            skill = workspace / ".agents/skills/engineering-compass"
            for name in (owner, child):
                path = skill / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"Full text of {name}\n", encoding="utf-8")
            child_read = {"executor": "expert", "command": f"cat {child}", "exit_code": 0,
                          "cwd": str(skill), "output": f"Full text of {child}"}
            handoff = {"event": "handoff", "executor": "expert", "dispatch": "r2",
                       "received_files": {owner: f"Full text of {owner}"}}
            prior = {owner}
            missing = trace_reads([child_read], workspace, prior)
            self.assertEqual(missing["available"], [owner])
            self.assertEqual(missing["by_executor"]["expert"]["order_findings"], [
                f"Owning entry not read before child: {owner} → {child}",
            ])
            restored = trace_reads([handoff, child_read, {"event": "context_compaction"}],
                                   workspace, prior)
            self.assertEqual(restored["available"], [])
            self.assertEqual(restored["by_executor"]["expert"]["available"], [owner, child])
            self.assertEqual(restored["by_executor"]["expert"]["order_findings"], [])
            reused = trace_reads([child_read], workspace, set(), {"expert": [owner]})
            self.assertEqual(reused["by_executor"]["expert"]["order_findings"], [])
            call = {"id": "r2", "tool": "spawnAgent", "receiverThreadIds": ["expert"],
                    "prompt": f"Applicable rule\n\nFull text of {owner}"}
            sent = {"event": "collaboration", "call": {**call, "status": "inProgress"}}
            received = {"event": "collaboration", "call": {**call, "status": "completed"}}
            self.assertEqual(trace_reads([sent, child_read, received], workspace, prior)
                             ["by_executor"]["expert"]["order_findings"], [])
            self.assertTrue(trace_reads([sent, child_read], workspace, prior)
                            ["by_executor"]["expert"]["order_findings"])
            sent["call"]["tool"] = received["call"]["tool"] = "sendInput"
            self.assertTrue(trace_reads([sent, child_read, received], workspace, prior)
                            ["by_executor"]["expert"]["order_findings"])

    def test_split_components_require_order_and_current_source_bytes(self):
        owner = "workflow.md"
        classifier = "workflow/classifiers/request.md"
        ui = "workflow/ui.md"
        graph = "workflow/ui/progress-graph.md"
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            skill = workspace / ".agents/skills/engineering-compass"
            texts = {name: f"# {name}" for name in (owner, classifier, ui, graph)}
            for name, text in texts.items():
                path = skill / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")

            def read(*paths):
                return {"command": "cat " + " ".join(paths), "cwd": str(skill), "exit_code": 0,
                        "output": "\n".join(texts[path] for path in paths)}

            message = {"event": "assistant_message", "text": "```text\n◆ Current step\n```"}
            initial = trace_reads([read(owner), read(classifier, ui), message], workspace, {})
            self.assertIn("The first classifier read must be in its own tool call", initial["order_findings"])
            self.assertIn(f"Progress graph shown before full read: {graph}", initial["order_findings"])
            partial = {**read(classifier, ui), "output": texts[classifier]}
            same_batch = trace_reads([read(owner), partial], workspace, {})
            self.assertEqual(same_batch["complete_reads"], [owner, classifier])
            self.assertIn("The first classifier read must be in its own tool call", same_batch["order_findings"])
            early = trace_reads([read(owner), {**read(ui), "output": "Partial interface"}], workspace, {})
            self.assertIn(f"Owning entry not read before child: {classifier} → {ui}", early["order_findings"])
            correct = trace_reads([read(owner), read(classifier), read(ui), read(graph), message], workspace, {})
            self.assertEqual(correct["order_findings"], [])
            (skill / graph).write_text("Changed graph procedure", encoding="utf-8")
            resumed = trace_reads([message], workspace, correct["available_digests"])
            self.assertNotIn(graph, resumed["available"])
            self.assertEqual(resumed["order_findings"], [f"Progress graph shown before full read: {graph}"])



class CoordinatorReadTraceTest(unittest.TestCase):
    def setUp(self):
        import shutil
        from test_workflow_structure import COMPASS, POINTERS, PRE_COORDINATOR, PROCEDURES

        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name)
        self.skill = self.workspace / ".agents/skills/engineering-compass"
        shutil.copytree(COMPASS, self.skill)
        self.task = "workflow/tasks/discovery/interview-operator.md"
        self.config = "rules/ui.md"
        self.entry = "workflow.md"
        self.index = "workflow/tasks.md"
        if PRE_COORDINATOR:
            # Exercise the trace parser before the new layout ships. Only the
            # temporary fixture gets the coordinator paths. Structure tests
            # independently check the actual 0.7.0 package.
            (self.skill / self.entry).write_text(f"# Workflow\n[Task index]({self.index})\n")
            (self.skill / self.index).write_text(f"[Interview operator]({self.task.removeprefix('workflow/')})\n")
            for source in POINTERS:
                (self.skill / source.relative_to(COMPASS)).write_text(f"# Compatibility only\n{source.name}\n")
            for source in PROCEDURES | {COMPASS / self.task}:
                path = self.skill / source.relative_to(COMPASS)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"# Fixture for {source.relative_to(COMPASS)}\n")

    def command(self, path, **fields):
        return {"command": "cat " + path, "cwd": str(self.skill), "exit_code": 0,
                "output": (self.skill / path).read_text(), **fields}

    def run_trace(self, *events):
        return trace_reads(events, self.workspace, {})

    def test_layout_depends_on_entry_links_and_complete_owners(self):
        from workflow_read_trace import workflow_layout
        from test_workflow_structure import WORK_ORDERS

        self.assertEqual(workflow_layout(self.skill), "work-orders" if WORK_ORDERS else "transition")
        classifier = self.skill / "workflow/classifiers/request.md"
        classifier.unlink()
        with self.assertRaises(ValueError):
            workflow_layout(self.skill)
        from test_workflow_structure import COMPASS, COMPATIBILITY
        for source in COMPATIBILITY:
            (self.skill / source.relative_to(COMPASS)).unlink(missing_ok=True)
        self.assertEqual(workflow_layout(self.skill), "work-orders" if WORK_ORDERS else "grouped")
        (self.skill / self.entry).write_text("# Workflow")
        with self.assertRaises(ValueError):
            workflow_layout(self.skill)

    def order_fixture(self, *, candidate=True):
        # Exercise both revisions regardless of which package has landed.
        path = self.skill / ORDERS
        text = f"# Workflow\n[Task index]({self.index})\n"
        if candidate:
            path.write_text("# Fixture work orders\nEstablish authority before action.")
            text += f"[Work orders]({ORDERS})\n"
        else:
            path.unlink(missing_ok=True)
        (self.skill / self.entry).write_text(text)

    def test_version_cannot_downgrade_a_broken_order_route(self):
        from workflow_read_trace import workflow_layout

        manifest = self.skill.parent.parent / "plugin.json"
        self.order_fixture(candidate=False)
        manifest.write_text('{"version":"0.8.0"}')
        self.assertEqual(workflow_layout(self.skill), "transition")
        manifest.write_text('{"version":"0.9.0"}')
        with self.assertRaises(ValueError):
            workflow_layout(self.skill)
        self.order_fixture()
        self.assertEqual(workflow_layout(self.skill), "work-orders")
        (self.skill / ORDERS).unlink()
        with self.assertRaises(ValueError):
            workflow_layout(self.skill)
        self.order_fixture()
        (self.skill / self.entry).write_text(f"[Task index]({self.index})")
        with self.assertRaises(ValueError):
            workflow_layout(self.skill)

    def test_only_verified_installed_root_counts_for_both_reader_paths(self):
        import shutil

        self.order_fixture()
        installed = self.workspace / "catalog/plugin/skills/engineering-compass"
        shutil.copytree(self.skill, installed)
        wrong = self.command(self.entry)
        good = {**wrong, "cwd": str(installed)}
        work = self.command(ORDERS, command=f"cat {installed / ORDERS}")
        with self.assertRaises(ValueError):
            trace_reads([], self.workspace, {}, skill_root=self.workspace)
        self.assertEqual(rule_reads([wrong, good, work], self.workspace, skill_root=installed),
                         [self.entry, ORDERS])
        trace = trace_reads([wrong, work], self.workspace, {}, skill_root=installed)
        self.assertNotIn(self.entry, trace["available"])
        self.assertIn(f"Owning entry not read before child: {self.entry} → {ORDERS}", trace["order_findings"])
        valid = trace_reads([good, work], self.workspace, {}, skill_root=installed)
        self.assertFalse(valid["order_findings"])
        self.assertEqual(valid["complete_reads"], [self.entry, ORDERS])
        pending = {**work, "event": "started", "call_id": "read"}
        self.assertTrue(trace_reads([good, pending], self.workspace, {},
                                    skill_root=installed)["order_findings"])

    def test_order_read_precedes_dependent_output_action_and_new_task(self):
        self.order_fixture()
        entry, orders = map(self.command, [self.entry, ORDERS])
        announcement = {"event": "assistant_message", "phase": "commentary", "text": "Checking scope"}
        answer = {"event": "assistant_message", "text": "This is a preference."}

        def problems(*events, prior=None):
            trace = trace_reads(events, self.workspace, prior or {}, expectations={
                "require": [ORDERS], "output_markers": ["I will edit"]})
            return trace["order_findings"]

        self.assertFalse(problems(announcement, entry, orders, answer))
        for checkpoint in (answer, {**announcement, "text": "I will edit"},
                           {**announcement, "text": "Приберу повтор."},
                           {"event": "started", "command": "touch labels.txt", "call_id": "attempt"},
                           {**announcement, "dependent": True},
                           {"event": "commitment"}, {"event": "decision_request"},
                           {"event": "write_attempt"}, {"event": "tool_started", "kind": "fileChange"}):
            with self.subTest(checkpoint=checkpoint):
                self.assertTrue(problems(entry, checkpoint, orders))
                self.assertTrue(problems(entry, {**orders, "output": "excerpt"}, checkpoint, orders))
                self.assertFalse(problems(entry, orders, checkpoint))
        for event in [
            {"event": "collaboration", "call": {"id": "s", "tool": "spawnAgent", "status": "completed"}},
            {"event": "executor_activity", "activity": {"kind": "started", "agentThreadId": "peer"}},
            {"event": "branch_assignment", "executor": "peer"},
        ]:
            self.assertIn(f"Missing complete source before dispatch: {ORDERS}", problems(event, entry, orders))
        self.assertTrue(problems(entry, self.command(self.index), self.command(self.task), orders))
        start = {**orders, "event": "started", "call_id": "orders"}
        end = {**start, "event": "completed"}
        self.assertTrue(problems(start, entry, end))
        self.assertTrue(problems(entry, start, answer, end))
        prior = self.run_trace(entry, orders)["available_digests"]
        self.assertFalse(problems(answer, prior=prior))
        self.assertTrue(problems({"event": "context_compaction"}, answer, prior=prior))
        (self.skill / ORDERS).write_text("# Changed order basis")
        self.assertTrue(problems(answer, prior=prior))

    def test_runner_selects_versioned_read_requirements_and_current_reuse(self):
        from run_workflow_skillopt import WorkflowReplay

        for candidate in (False, True):
            self.order_fixture(candidate=candidate)
            replay = WorkflowReplay(None, [], "")
            replay.usage.routing, replay.usage.commands_by_turn, replay.usage.input_tokens = [], [], 0

            def record(checks, paths):
                turn = {"request": "test", "coordinator_reads": {"defer": [self.task]},
                        "work_orders_reads": checks}
                commands = [*map(self.command, paths), {"event": "assistant_message", "text": "done"}]
                replay.record_turn([], turn, (["done"], 1, commands), self.workspace)
                return replay.usage.routing[-1]

            status = record({"defer": [ORDERS]}, [self.entry])
            self.assertFalse(status["failures"])
            missing = record({"require": [ORDERS]}, [])
            self.assertEqual(bool(missing["failures"]), candidate)
            self.assertIn(self.task, missing["expectations"]["defer"])
            if candidate:
                self.assertFalse(record({"require": [ORDERS]}, [ORDERS])["failures"])
                self.assertFalse(record({"reuse": [ORDERS]}, [])["failures"])
                (self.skill / ORDERS).write_text("# Another revision")
                stale = record({"reuse": [ORDERS]}, [ORDERS])
                self.assertIn(f"Rule unavailable for reuse: {ORDERS}", stale["failures"])
                self.assertTrue(record({"defer": [ORDERS]}, [ORDERS])["failures"])

    def test_graph_requires_real_index_and_independently_observed_progress(self):
        from run_workflow_skillopt import candidate_acceptance, graph_checkpoints
        from workflow_read_trace import source_digest

        index = self.skill / self.index
        verify = "workflow/tasks/assessment/verify-actual-result.md"
        review = "workflow/tasks/assessment/conduct-independent-review.md"
        index.write_text(f"- [Verify actual result]({verify.removeprefix('workflow/')})\n"
                         f"- [Conduct independent review]({review.removeprefix('workflow/')})")
        graph = ("```text\n◆ Review\n  ├─ ● Verify actual result\n  │    35/35\n"
                 "  ╰─ ◆ Conduct independent review\n       Round 2 · Synthesis (HEAD)\n       Accepted 1/3\n```")
        expected = {"focus": "Synthesis", "tasks": [["●", "Verify actual result", "35/35"],
                    ["◆", "Conduct independent review", "Synthesis"]], "loop": ["synthesis", 2, 1, 3]}
        expected["invocations"] = [["links", "35/35", "completed"], ["review", "Synthesis", "running"]]
        observation = {"event": "graph_observation", "source": "environment",
                       "index_digest": source_digest(index), "loop": ["synthesis", 2, 1, 3],
                       "tasks": [["completed", verify, "links", "35/35"],
                                 ["running", review, "review", "Synthesis"]]}
        message = {"event": "assistant_message", "text": graph}

        def outcome(*records, checkpoints=None):
            failures, gaps = graph_checkpoints(records, self.skill, checkpoints or [expected])
            return candidate_acceptance({"hard": 1, "routing_by_turn": [{"failures": failures, "unverified": gaps}]})

        self.assertTrue(outcome(observation, message)["complete"])
        pending = {**expected, "detail": "C received, awaiting acceptance"}
        self.assertFalse(outcome(observation, message, checkpoints=[pending])["routing_passed"])
        confirmed = {**message, "text": graph.replace("Accepted 1/3", "Accepted 1/3 · C received, awaiting acceptance")}
        self.assertTrue(outcome(observation, confirmed, checkpoints=[pending])["complete"])
        reads = [self.command(self.entry), self.command("workflow/ui.md"),
                 self.command("workflow/ui/progress-graph.md")]
        early = trace_reads([*reads, message, self.command(self.index)], self.workspace, {},
                            expectations={"require": [self.index]})
        self.assertIn(f"Indexed graph shown before full read: {self.index}", early["order_findings"])
        self.assertFalse(outcome(message, observation)["complete"])
        self.assertTrue(outcome({**observation, "source": "assistant"}, message)["trace_unverified"])
        self.assertTrue(outcome(observation, message, message, checkpoints=[expected, expected])["trace_unverified"])
        for changed in ({"tasks": [["completed", verify], ["planned", review]]},
                        {"tasks": [["completed", verify, "links", "35/35"], ["waiting", review, "review", "Synthesis"]]},
                        {"loop": ["initial", 2, 1, 3]}, {"loop": ["synthesis", 2, 0, 3]}):
            self.assertFalse(outcome({**observation, **changed}, message)["routing_passed"])
        for wrong in (graph.replace("Round 2", "Round 99"), graph.replace("Round 2", ""),
                      graph.replace("1/3", "2/3"), graph.replace("Verify actual", "Verify the actual"),
                      graph.replace("1/3", "2/3").replace("35/35", "35/35 and 1/3"),
                      graph.replace("◆ Conduct", "○ Conduct"), graph.replace("├─", " "), ""):
            self.assertFalse(outcome(observation, {**message, "text": wrong})["routing_passed"])

    def test_wait_and_focus_stay_with_their_invocation(self):
        from run_workflow_skillopt import graph_checkpoints
        from workflow_read_trace import source_digest
        index = self.skill / self.index
        path = "workflow/tasks/assessment/verify-actual-result.md"
        title = "Verify actual result"
        index.write_text(f"- [{title}](tasks/assessment/verify-actual-result.md)")
        graph = (f"```text\n◆ Review\n  ├─ ◆ {title}\n  │    [Paused] Awaiting X (HEAD)\n"
                 f"  ╰─ ◆ {title}\n       Checking Y\n```")
        expectation = {"focus": "Awaiting X", "tasks": [["◆", title, "X"], ["◆", title, "Y"]],
                       "invocations": [["one", "X", "waiting"], ["two", "Y", "running"]]}
        evidence = {"event": "graph_observation", "source": "environment", "index_digest": source_digest(index),
                    "tasks": [["waiting", path, "one", "X"], ["running", path, "two", "Y"]]}

        def findings(observed, text):
            return graph_checkpoints([observed, {"event": "assistant_message", "text": text}],
                                     self.skill, [expectation])[0]
        self.assertFalse(findings(evidence, graph))
        self.assertTrue(findings(evidence, graph.replace("[Paused] ", "").replace("Checking", "[Paused] Checking")))
        for status in ["running", "unknown", "pending", "failed", "cancelled"]:
            changed = {**evidence, "tasks": [[status, path, "one", "X"], ["waiting", path, "two", "Y"]]}
            self.assertTrue(findings(changed, graph))
        self.assertTrue(findings({**evidence, "tasks": [["waiting", path, "two", "Y"],
                                                        ["running", path, "one", "X"]]}, graph))

    def test_runner_schema_preserves_legacy_and_checks_multi_stream_inputs(self):
        from run_workflow_skillopt import validate_cases

        case = {"id": "case", "family": "review", "split": "test", "turns": [
            {"request": "Review", "checks": ["Report"]}]}
        loop = {"spawns": 8, "streams": 4, "phases": ["initial", "synthesis"], "capacity": 2,
                "simultaneous": False, "allowed_transfers": ["initial", "synthesis"]}
        for valid in (case, {**case, "delegation": {"spawns": 4}}, {**case, "delegation": loop}):
            self.assertEqual(validate_cases([valid]), [valid])
        for invalid in ({"streams": 1}, {"streams": 2.5}, {"capacity": True}, {"phases": []},
                        {"allowed_transfers": ["unknown"]}, {"prior_results": {"A": {}}}):
            with self.assertRaises(ValueError):
                validate_cases([{**case, "delegation": {**loop, **invalid}}])

    def test_content_search_under_a_directory_targets_children_without_reading_them_in_full(self):
        child = "rules/ui/state-transition-maps.md"
        for command in ("rg transition rules/ui", "grep -ril transition rules/ui"):
            search = self.command(self.config, command=command, output="transition")
            trace = self.run_trace(self.command(self.entry), search)
            self.assertIn(child, trace["references"])
            self.assertNotIn(child, trace["available"])
            self.assertIn(f"Owning entry not read before child: {self.config} → {child}", trace["order_findings"])

    def test_unresolved_command_showing_a_whole_source_cannot_certify_the_route(self):
        event = self.command(self.config, command='cat "$(resolve-path)"')
        trace = self.run_trace(event)
        self.assertNotIn(self.config, trace["complete_reads"])
        self.assertIn(f"Unverified source in command output: {self.config}", trace["order_findings"])

    def test_comments_do_not_hide_a_read_and_grep_patterns_are_not_file_reads(self):
        for comment in ("# skip", "pwd # skip", "# don't skip"):
            cmd = comment + " " + chr(92) + "\nhead -n 1 rules/ui.md"
            trace = self.run_trace(self.command(self.config, command=cmd, output="# UI"))
            self.assertEqual(trace["references"], [self.config])
            self.assertFalse(trace["complete_reads"])
            self.assertTrue(trace["order_findings"])
        for grep in ('grep -F "$d/ui.md"', 'grep -e "$d/ui.md"', 'rg -F "$d/ui.md"', 'grep -nFeUI'):
            cmd = "d=rules; " + grep + " context-map.md"
            trace = self.run_trace(self.command("context-map.md", command=cmd, output="match"))
            self.assertEqual(trace["references"], ["context-map.md"])
        for arg in ("-f $d/ui.md", "-nFf $d/ui.md", "-nf$d/ui.md", "--file=$d/ui.md"):
            cmd = f"d=rules; grep {arg} context-map.md"
            trace = self.run_trace(self.command("context-map.md", command=cmd, output="match"))
            self.assertEqual(trace["references"], [self.config, "context-map.md"])
        for cmd in ("rg -nF -g rules/ui.md -f context-map.md", "rg -lFfcontext-map.md -g rules/ui.md"):
            trace = self.run_trace(self.command("context-map.md", command=cmd, output="match"))
            self.assertEqual(trace["references"], ["context-map.md", self.config])

    def test_static_search_keeps_targets_with_context_flags_and_attached_values(self):
        for cmd in ("grep -n --context UI rules/ui.md", "grep -lFdrecurse --include=ui.md UI rules",
                    "rg -lFf=rules/ui.md context-map.md", "rg -lFfcontext-map.md -g rules/ui.md -d 2",
                    "rg -lFfcontext-map.md -g rules/ui.md --sort path --color never",
                    'd=rules; rg -lFfcontext-map.md -ng"$d/ui.md"', 'd=rules; rg -0Ff$d/ui.md context-map.md',
                    "grep -F -e Name#id -e 'UI\nother' rules/ui.md"):
            with self.subTest(cmd=cmd):
                trace = self.run_trace(self.command(self.config, command=cmd, output="match"))
                self.assertIn(self.config, trace["references"])
                self.assertTrue(trace["order_findings"])

        for cmd in ("'/bin/sh' -c 'grep -l UI rules/ui.md'", "/bin/sh '-c' 'grep -l UI rules/ui.md'",
                    "/bin/sh -c 'grep -l UI rules/ui.md' # check",
                    "rg -le '#' --ignore-file rules/ui.md rules/product.md",
                    "rg -le '#' -g 'rules/**/ui.md'"):
            self.assertIn(self.config, self.run_trace(self.command(self.config, command=cmd, output="match"))["references"])
        for cmd in ("rg -le '#' --iglob rules/product.md", """d=rules; rg -le '#' -ng'rules/product.md' -ng'$d/ui.md' ."""):
            self.assertEqual(self.run_trace(self.command(self.config, command=cmd, output="match"))["references"],
                             ["rules/product.md"])
        cmd = """d=rules; rg -le '#' -ng"$d/*.md" -ng"!$d/ui.md" ."""
        expected = {p.relative_to(self.skill).as_posix() for p in (self.skill / "rules").glob("*.md")} - {self.config}
        self.assertEqual(set(self.run_trace(self.command(self.config, command=cmd, output="match"))["references"]), expected)
        for extra in ("", "-g rules/ui/verification.md"):
            cmd = f"rg -le '#' -g '!rules/*' {extra} context-map.md rules"
            event = self.command("context-map.md", command=cmd, output="context-map.md")
            self.assertEqual(self.run_trace(event)["references"], ["context-map.md"])
        for pattern in ("context-map.md", "Context-Map.md"):
            event = self.command("context-map.md", command=f"rg -il ui --iglob {pattern}", output="match")
            self.assertEqual(self.run_trace(event)["references"], ["context-map.md"])
        for depth in (1, 2):
            cmd = f"rg -lF -f context-map.md -g rules/ui.md -g context-map.md --max-depth {depth}"
            event = self.command("context-map.md", command=cmd, output="match")
            self.assertEqual(self.config in self.run_trace(event)["references"], depth == 2)

    def test_excluding_contents_preserves_traversal_and_grep_filters_files_separately(self):
        child = "rules/operations/recovery.md"

        def targets(command):
            return self.run_trace(self.command("context-map.md", command=command, output="match"))["references"]

        self.assertEqual(targets("rg -le '#' -g '!rules/**' -g rules/ui.md ."), [self.config])
        self.assertEqual(targets(f"rg -le '#' -g '!rules/operations/**' -g {child} rules"), [child])
        self.assertEqual(targets("grep -rl --exclude=operations --include=recovery.md '#' rules"), [child])
        self.assertEqual(targets("grep -rl --include=recovery.md --exclude-dir=operations '#' rules"), [])

        for glob, iglob, allowed in ((child, "!rules/operations/**", False),
                                     ("!rules/operations/**", child.upper(), True)):
            for flags in (f"--iglob '{iglob}' -g '{glob}'", f"-g '{glob}' --iglob '{iglob}'"):
                self.assertEqual(child in targets(f"rg -le '#' {flags} context-map.md ."), allowed)

    def test_grep_directory_filters_use_the_walk_root_spelling_and_basename(self):
        for root, pattern, excluded in (
            (".", "rules/operations", False), (".", "./rules/operations", True),
            ("./rules", "rules/operations", False), ("rules", "rules/operations", True),
            ("rules", "/rules/operations", False), ("rules", "{operations,ui}", False),
            ("./rules//", "./rules/operations", False), ("./rules//", "./rules//operations", True),
            ("rules/operations rules/operations.md", "rules/[^o]*", False),
            ("rules", "operations", True), ("rules/operations rules/operations.md", "operations", True),
        ):
            with self.subTest(root=root, pattern=pattern):
                cmd = f"grep -rl --exclude-dir='{pattern}' --include=recovery.md --include=operations.md '#' {root}"
                trace = self.run_trace(self.command("rules/operations.md", command=cmd, output="match"))
                self.assertIn("rules/operations.md", trace["references"])
                self.assertEqual("rules/operations/recovery.md" not in trace["references"], excluded)

    def test_grep_matches_file_name_and_spelled_path_in_option_order(self):
        child = "rules/operations/recovery.md"
        for root, filters, found in (
            ("./rules/operations", "--include='[^r]*' --exclude=observability.md", True),
            ("rules/operations", "--include='[^r]*' --exclude=observability.md", False),
            ("./rules//operations", "--include=./rules//operations/recovery.md", True),
            ("./rules/operations", "--include=recovery.md --exclude=./rules/operations/recovery.md", False),
            ("./rules", "--exclude=./rules/operations/recovery.md --include=recovery.md", True),
            ("rules", "--include={recovery,observability}.md", True),
            ("rules", "--include='{recovery,observability}.md'", False),
            (child, "--include=other.md", False),
        ):
            with self.subTest(root=root, filters=filters):
                cmd = f"grep -rl {filters} '#' {root}"
                event = self.command(child, command=cmd, output="match")
                self.assertEqual(child in self.run_trace(event)["references"], found)

    def test_grep_filters_receive_expanded_filenames_for_static_operands(self):
        child = "rules/operations/recovery.md"
        sibling = "rules/operations/observability.md"
        for operand, filters, expected in (
            ("./rules/operations/r*.md", "--include=recovery.md", [child]),
            ("rules/operations/[r]*.md", "--exclude='[^r]*.md'", [child]),
            ("rules/operations/*.md", "--include=recovery.md", [child]),
            ("rules/operations/*.md", "--exclude=recovery.md", [sibling]),
            ("./rules//oper*/r*.md", "--include=./rules//operations/recovery.md", [child]),
        ):
            with self.subTest(operand=operand, filters=filters):
                cmd = f"grep -rl {filters} '#' {operand}"
                event = self.command(child, command=cmd, output="match")
                self.assertEqual(self.run_trace(event)["references"], expected)

    def test_quoted_file_masks_are_literal_but_quoted_grep_filters_remain_active(self):
        prefix = "grep -rl --include='*.md' '#' "
        child = "rules/operations/recovery.md"
        sibling = "rules/operations/observability.md"
        for mask in ("rules/operations/r*.md", "rules/operations/r?covery.md", "rules/operations/[r]*.md"):
            for quote in ("'", '"', ""):
                with self.subTest(quote=quote, mask=mask):
                    cmd = prefix + quote + mask + quote + " " + sibling
                    event = self.command(sibling, command=cmd, output="match")
                    self.assertEqual(self.run_trace(event)["references"], [sibling] if quote else [child, sibling])

    def test_shell_negation_and_matching_directory_roots_before_grep_filters(self):
        child = "rules/operations/recovery.md"
        sibling = "rules/operations/observability.md"
        filters = "grep -rl --include=recovery.md --include=observability.md '#' "
        for command, expected in (
            (filters + "rules/operations/[^r]*.md", [sibling]),
            (filters + "'rules/operations/r*.md' " + sibling, [sibling]),
            ("grep -rl --include=recovery.md '#' rules/oper*/", [child]),
            ("grep -rl --include=recovery.md --exclude-dir=operations '#' rules/oper*", []),
            ("grep -rl --exclude=recovery.md '#' rules/oper*/", [sibling]),
            ("grep -rl --exclude=recovery.md '#' rules/oper*", [sibling, "rules/operations.md"]),
        ):
            with self.subTest(command=command):
                event = self.command(sibling, command=command, output="match")
                self.assertEqual(self.run_trace(event)["references"], expected)

    def test_unquoted_directory_alternatives_and_negated_path_classes(self):
        prefix = "grep -rl --include=operations.md --include=recovery.md --exclude-dir="
        child = "rules/operations/recovery.md"
        for arg, include in (("{operations,ui}", False), ("'{operations,ui}'", True),
                             ('"{operations,ui}"', True), ("rules/{operations,ui}", False)):
            cmd = prefix + arg + " '#' rules"
            event = self.command("rules/operations.md", command=cmd, output="match")
            self.assertEqual(child in self.run_trace(event)["references"], include, cmd)
        for char in ("^", "!"):
            cmd = f"rg -n recovery --iglob '!rules/operations/[{char}r]*' -g 'rules/operations/*.md' rules/operations"
            event = self.command("rules/operations.md", command=cmd, output="match")
            self.assertEqual(self.run_trace(event)["references"], [child])

    def test_directory_search_respects_filename_filters_without_counting_the_filter_as_a_path(self):
        def search(command):
            event = self.command(self.config, command=command, output="transition")
            return self.run_trace(self.command(self.entry), self.command("context-map.md"),
                                  self.command(self.config), event)

        expected = search("rg -l transition rules/ui/*.md")
        self.assertIn("rules/ui/state-transition-maps.md", expected["references"])
        self.assertFalse(expected["order_findings"])
        for cmd in ("rg -l -g '*.md' transition rules/ui", "rg --glob='!*.yaml' transition rules/ui",
                    "rg -g'*.md' -e transition rules/ui", "grep -rl --include='*.md' transition rules/ui"):
            self.assertEqual(search(cmd), expected, cmd)
        self.assertTrue(search("rg -l transition rules/ui")["order_findings"])

    def test_new_work_requires_entry_checks_before_contract_but_lookup_does_not(self):
        from run_workflow_skillopt import WorkflowReplay
        from workflow_read_trace import EXECUTION, WORK_INPUTS

        def failures(paths, execute):
            replay = WorkflowReplay(None, [], "")
            replay.usage.routing, replay.usage.commands_by_turn, replay.usage.input_tokens = [], [], 0
            needs = [self.task, EXECUTION] if execute else [self.task]
            turn = {"request": "test", "coordinator_reads": {"require": needs}}
            replay.record_turn([], turn, (["ok"], 1, list(map(self.command, paths))), self.workspace)
            return replay.usage.routing[0]["failures"]

        lookup = [self.entry, self.index, self.task]
        self.assertEqual(failures(lookup, False), [])
        self.assertEqual(failures([self.entry, self.index, *WORK_INPUTS, self.task], True), [])
        self.assertIn(f"Required full read not verified: {self.task}",
                      failures([self.entry, self.index, *WORK_INPUTS], True))
        for missing in WORK_INPUTS:
            order = [self.entry, self.index, *(WORK_INPUTS - {missing}), self.task]
            self.assertIn(f"Required full read not verified: {missing}", failures(order, True))
            self.assertIn(f"main: Missing complete source before contract {self.task}: {missing}",
                          failures([*order, missing], True))

    def test_marked_operator_output_requires_complete_sources_at_delivery(self):
        from run_workflow_skillopt import WorkflowReplay
        from workflow_read_trace import EXECUTION, WORK_INPUTS

        def failures(*events):
            replay = WorkflowReplay(None, [], "")
            replay.usage.routing, replay.usage.commands_by_turn, replay.usage.input_tokens = [], [], 0
            turn = {"request": "test", "coordinator_reads": {
                "require": [EXECUTION, docs, detail], "output_markers": ["exports status A7"],
            }}
            reads = list(map(self.command, [self.entry, *WORK_INPUTS]))
            replay.record_turn([], turn, (["done"], 1, reads + list(events)), self.workspace)
            return replay.usage.routing[0]["failures"]

        docs, detail = "rules/documentation.md", "rules/documentation/document-structure.md"
        parent, source = map(self.command, [docs, detail])
        progress = {"event": "assistant_message", "text": "Checking the operator contract"}
        answer = {**progress, "text": "Timed out. Check with exports  status A7."}
        missing = f"main: Missing complete source before marked output: {detail}"
        self.assertEqual(failures(progress, parent, source, answer), [])
        self.assertEqual(failures({**answer, "executor": "other"}, parent, source, answer), [])
        self.assertIn(missing, failures(answer, parent, source, progress))
        self.assertIn(missing, failures(parent, {**source, "output": "partial"}, answer, source, answer))
        self.assertIn(missing, failures(parent, source, {"event": "context_compaction"}, answer))

    def test_received_text_supersedes_requested_payload_at_actual_receipt(self):
        path = "context-map.md"
        payload = (self.skill / path).read_text()
        send = {"event": "collaboration", "call": {"id": "s", "tool": "spawnAgent", "status": "completed",
                                                   "receiverThreadIds": ["worker"], "prompt": payload}}
        read = self.command(self.config, executor="worker")
        receipt = {"event": "executor_input", "executor": "worker", "turn": "t", "text": payload}

        def issues(*events):
            return self.run_trace(send, *events)["by_executor"]["worker"]["order_findings"]

        self.assertFalse(issues(receipt, read))
        self.assertTrue(issues(read, receipt))
        self.assertTrue(issues({**receipt, "text": "packet"}, read))
        self.assertTrue(issues({**receipt, "turn": None}, read))

    def test_receipt_on_another_turn_does_not_hide_the_current_dispatch(self):
        who = {"executor": "worker", "turn": "t1", "invocation": "new", "phase": "review"}
        earlier = {"event": "executor_input", "executor": "worker", "turn": "t0",
                   "text": (self.skill / "principles.md").read_text()}
        child, parent = "rules/documentation/document-structure.md", "rules/documentation.md"
        owner = (self.skill / parent).read_text()
        current = {**who, "event": "executor_input", "text": owner}
        act = {**who, "event": "act"}
        result = {**who, "event": "executor_result", "phase": "final_answer", "text": "Reply"}

        for mode in ({"kind": "direct"}, {"contract": self.task}):
            scope = {**who, **mode, "event": "assignment", "dispatch": "d"}
            text = "\n".join((self.skill / p).read_text() for p in ("principles.md", self.task, child))
            send = {"event": "collaboration", "call": {"id": "d", "tool": "followupTask",
                    "status": "completed", "receiverThreadIds": ["worker"], "prompt": text}}

            def issues(*events):
                trace = self.run_trace(earlier, *events, result)
                return trace["by_executor"]["worker"]["order_findings"]

            self.assertEqual(issues(scope, send, act), [
                f"Missing complete source before act: {parent}",
                f"Missing complete source before return t1: {parent}"])
            start = {**send, "call": {**send["call"], "status": "inProgress"}}
            receipt = {**current, "text": text + "\n" + owner}
            self.assertFalse(issues(scope, send, receipt, act))
            self.assertFalse(issues({**earlier, "turn": None}, scope, send, receipt, act))
            self.assertTrue(issues(scope, send, act, receipt))
            complete = {**send, "call": {**send["call"], "prompt": receipt["text"]}}
            compact = {"event": "context_compaction", "executor": "worker"}
            self.assertFalse(issues(compact, scope, complete, act))
            self.assertIn("Unverified input before act for turn: t1", issues(scope, start, act, complete))
            self.assertIn("Unverified input before executor_result for turn: t1", issues(scope, start, act))
            unrelated = {**send, "call": {**send["call"], "id": "other"}}
            self.assertIn("Unverified assignment for received rules: other",
                          issues(compact, scope, complete, unrelated, act))
            self.assertTrue(issues(compact, scope, complete, {**current, "text": "incomplete"}, act))

    def test_dispatch_needs_its_own_delivery_to_the_assigned_worker_before_action(self):
        who = {"executor": "worker", "turn": "t", "invocation": "i", "phase": "review"}
        basis = "\\n".join((self.skill / p).read_text() for p in ("principles.md", self.task))
        early = {**who, "event": "executor_input", "text": basis}
        act = {**who, "event": "act"}
        result = {**who, "event": "executor_result", "phase": "final_answer", "text": "Reply"}
        for mode in ({"kind": "direct"}, {"contract": self.task}):
            for binding in ({}, {"dispatch": "d"}):
                dispatch = binding.get("dispatch", "i")
                scope = {**who, **mode, **binding, "event": "assignment"}
                call = {"tool": "sendInput", "id": dispatch, "receiverThreadIds": ["worker"], "prompt": basis}
                start = {"event": "collaboration", "call": {**call, "status": "inProgress"}}
                success = {**start, "call": {**call, "status": "completed"}}
                failed = {**start, "call": {**call, "status": "failed"}}
                other = {**success, "call": {**success["call"], "receiverThreadIds": ["other"]}}
                receipt = {**who, "event": "handoff", "dispatch": dispatch, "received_files": {}}

                def issues(*events):
                    return self.run_trace(early, scope, *events)["by_executor"]["worker"]["order_findings"]

                self.assertFalse(issues(start, success, act, result))
                self.assertFalse(issues(start, success, early, act, result))
                # When receipt is observable, never backdate the sender's text
                # to fill in a partial or late delivery.
                def from_scratch(*events):
                    return self.run_trace(scope, start, success, *events)["by_executor"]["worker"]["order_findings"]

                self.assertFalse(from_scratch(early, receipt, act, result))
                contradictory = {**receipt, "executor": "other",
                                 "received_files": {"principles.md": (self.skill / "principles.md").read_text()}}
                self.assertIn("Unverified input before act for turn: t", from_scratch(contradictory, act, result))
                self.assertIn("Unverified input before act for turn: t",
                              from_scratch(act, result, early, receipt))
                self.assertIn("Missing complete source before act: principles.md",
                              from_scratch({**early, "text": "Partial"}, receipt, act, result))
                self.assertIn("Unverified input before act for turn: t",
                              from_scratch(act, result, {**early, "turn": None}))
                wrong = self.run_trace(scope, {**early, "dispatch": "other"}, act, result)
                self.assertIn("Unverified input before act for turn: t", wrong["by_executor"]["worker"]["order_findings"])
                self.assertIn("Unverified input before act for turn: t",
                              issues({**receipt, "executor": "other"}, act, result))
                previous = {**scope, "dispatch": "x"}
                old = {**success, "call": {**success["call"], "id": "x", "prompt": "previous"}}
                ambiguous = self.run_trace(previous, old, scope, start, success, act, result, early)
                self.assertIn("Unverified input before act for turn: t",
                              ambiguous["by_executor"]["worker"]["order_findings"])
                for events in ((start, failed, act, result), (start, act, result, success),
                               (start, other, act, result), (act, result, receipt),
                               ({**receipt, "dispatch": "other"}, start, act, result, success)):
                    problems = issues(*events)
                    self.assertIn("Unverified input before act for turn: t", problems)
                    self.assertIn("Unverified input before executor_result for turn: t", problems)

    def test_coordinator_finishes_each_owner_before_rule_lookup(self):
        for executor in ("main", "nested"):
            def issues(paths):
                commands = (self.command(path, executor=executor) for path in paths)
                return trace_reads(commands, self.workspace, {})["by_executor"][executor]["order_findings"]

            self.assertTrue(issues(["principles.md"]))
            self.assertTrue(issues(["context-map.md"]))
            self.assertTrue(issues([self.entry, self.config]))
            self.assertFalse(issues([self.entry, "context-map.md", self.config]))
        assignment = {"event": "assignment", "executor": "worker", "invocation": "i",
                      "phase": "initial", "contract": self.task, "configuration": [self.config]}
        read = self.command(self.config, executor="worker")
        self.assertFalse(self.run_trace(assignment, read)["by_executor"]["worker"]["order_findings"])
        other = self.command("rules/product.md", executor="worker")
        self.assertTrue(self.run_trace(assignment, other)["by_executor"]["worker"]["order_findings"])

    def test_index_must_be_available_at_start_even_when_completion_is_ordered(self):
        trace = self.run_trace(self.command(self.entry),
                               self.command(self.index, event="started", call_id="i"),
                               self.command(self.task, event="started", call_id="t"),
                               self.command(self.index, event="completed", call_id="i"),
                               self.command(self.task, event="completed", call_id="t"))
        self.assertIn(f"Owning entry not read before child: {self.index} → {self.task}", trace["order_findings"])
        self.assertFalse(self.run_trace(*map(self.command, (self.entry, self.index, self.task)))["order_findings"])
        self.assertTrue(self.run_trace(self.command(self.entry, output="excerpt"),
                                       self.command(self.index))["order_findings"])

    def test_recipient_needs_its_assigned_text_and_configuration_before_action(self):
        assignment = {"event": "assignment", "executor": "worker", "invocation": "i",
                      "phase": "initial", "contract": self.task, "configuration": [self.config]}
        act = {**assignment, "event": "act"}
        read = self.command(self.task, executor="worker")
        handoff = {"event": "handoff", "executor": "worker", "dispatch": "i",
                   "received_files": {name: (self.skill / name).read_text()
                                      for name in (self.config, "principles.md")}}

        def issues(*events):
            return self.run_trace(*events)["by_executor"]["worker"]["order_findings"]

        self.assertTrue(issues(read))
        self.assertTrue(issues(assignment, {"event": "context_compaction", "executor": "worker"},
                               read, handoff, act))
        self.assertTrue(issues(assignment, read, act, handoff))
        self.assertTrue(issues(assignment, read, handoff, {**act, "phase": "synthesis"}))
        self.assertEqual(issues(assignment, read, handoff, act), [])
        self.assertTrue(issues(assignment, read, handoff,
                               {"event": "context_compaction", "executor": "worker"}, act))

    def test_delegated_work_needs_current_principles_before_acting(self):
        principle, child = "principles.md", "rules/ui/verification.md"
        assignment = {"event": "assignment", "executor": "worker", "invocation": "i",
                      "phase": "initial", "contract": self.task,
                      "configuration": [principle, self.config, child]}
        act = {"event": "act", "executor": "worker", "invocation": "i", "phase": "initial"}
        contract, read, owner, detail = (self.command(name, executor="worker")
                                         for name in (self.task, principle, self.config, child))

        def issues(*events):
            return self.run_trace(*events)["by_executor"]["worker"]["order_findings"]

        self.assertEqual(issues(assignment, contract, read, owner, detail, act), [])
        self.assertTrue(issues(assignment, contract, read, detail, owner, act))
        self.assertTrue(issues({**assignment, "phase": ""}, read))
        omitted = {**assignment, "configuration": [self.config, child]}
        self.assertTrue(issues(omitted, read))
        expected = ["Missing complete source before act: principles.md"]
        received = {"event": "handoff", "executor": "worker", "dispatch": "i",
                    "received_files": {principle: (self.skill / principle).read_text()}}
        self.assertEqual(issues(omitted, contract, owner, detail, act, received),
                         ["Unverified input before act for turn: None", *expected])
        self.assertEqual(issues(omitted, contract, owner, detail, received, act), [])
        stale = {**received, "received_files": {principle: "prior revision"}}
        self.assertEqual(issues(self.command(principle), omitted, contract, owner, detail, stale, act), expected)

    def test_handed_off_child_requires_all_owners_even_when_omitted_from_assignment(self):
        for child, owners in [("rules/ui/verification.md", [self.config]),
                              ("rules/ui/pattern-catalog.yaml", [self.config, "rules/ui/design-system.md"])]:
            assignment = {"event": "assignment", "executor": "expert", "invocation": "i",
                          "phase": "review", "contract": self.task, "configuration": [child]}
            act = {**assignment, "event": "act"}
            texts = {name: (self.skill / name).read_text()
                     for name in ("principles.md", self.task, child, *owners)}

            def issues(files):
                packet = {"event": "handoff", "executor": "expert", "dispatch": "i", "received_files": files}
                return self.run_trace(assignment, packet, act)["by_executor"]["expert"]["order_findings"]

            self.assertFalse(issues(texts))
            for missing in owners:
                with self.subTest(child=child, missing=missing):
                    self.assertEqual(issues({p: text for p, text in texts.items() if p != missing}),
                                     [f"Missing complete source before act: {missing}"])

    def test_packet_cannot_hide_a_missing_owner_by_omitting_the_child_from_configuration(self):
        who = {"executor": "worker", "turn": "t"}
        scope = {**who, "invocation": "i", "phase": "review"}
        assignment = {**scope, "event": "assignment", "contract": self.task, "configuration": ["principles.md"]}
        act = {**scope, "event": "act"}
        result = {**who, "event": "executor_result", "phase": "final_answer", "text": "Review"}
        parent, child = "rules/documentation.md", "rules/documentation/document-structure.md"
        texts = {p: (self.skill / p).read_text() for p in ("principles.md", self.task, child)}
        packet = {**who, "event": "handoff", "dispatch": "i", "received_files": texts}

        def issues(*events):
            return self.run_trace(assignment, *events, act, result)["by_executor"]["worker"]["order_findings"]

        expected = [f"Missing complete source before act: {parent}",
                    f"Missing complete source before return t: {parent}"]
        self.assertEqual(issues(packet), expected)
        self.assertEqual(issues({**who, "event": "executor_input", "text": "\n".join(texts.values())}), expected)
        self.assertFalse(issues({**packet, "received_files": {**texts, parent: (self.skill / parent).read_text()}}))
        self.assertFalse(issues({**packet, "turn": "earlier", "dispatch": "previous"}))

    def test_dispatch_links_owner_evidence_to_the_right_assignment(self):
        who = {"executor": "worker", "turn": "t", "invocation": "i", "phase": "draft"}
        scope = {**who, "event": "assignment", "configuration": ["principles.md"]}
        act = {**who, "event": "act"}
        result = {**who, "event": "executor_result", "phase": "final_answer", "text": "Reply"}
        owner, child = "rules/documentation.md", "rules/documentation/document-structure.md"
        files = ["principles.md", child, self.task]

        def issues(assignment, dispatch, paths):
            payload = "\n".join((self.skill / path).read_text() for path in paths)
            send = {"event": "collaboration", "call": {"status": "completed", "tool": "spawnAgent",
                    "id": dispatch, "receiverThreadIds": ["worker"], "prompt": payload}}
            return self.run_trace(send, assignment, act, result)["by_executor"]["worker"]["order_findings"]

        for assignment in ({**scope, "kind": "direct"}, {**scope, "contract": self.task}):
            self.assertIn("Unverified assignment for received rules: unrelated",
                          issues(assignment, "unrelated", files))
            for dispatch in ("i", "separate"):
                linked = assignment if dispatch == "i" else {**assignment, "dispatch": dispatch}
                self.assertEqual(issues(linked, dispatch, files), [
                    f"Missing complete source before act: {owner}",
                    f"Missing complete source before return t: {owner}"])
                self.assertFalse(issues(linked, dispatch, [*files, owner]))
        for invalid in (self.index, "workflow/tasks/implement-approved-change.md", "principles.md"):
            findings = issues({**scope, "contract": invalid}, "i", ["principles.md", invalid])
            self.assertIn("Unverified action assignment", findings)
            self.assertIn("Unverified assignment for returned turn: t", findings)

    def test_explicit_direct_action_needs_its_sources_without_an_indexed_contract(self):
        who = {"executor": "worker", "turn": "t"}
        files = ["principles.md", "rules/documentation.md", "rules/documentation/document-structure.md"]
        scope = {**who, "invocation": "i", "phase": "draft"}
        assignment = {**scope, "event": "assignment", "configuration": files}
        direct = {**assignment, "kind": "direct"}
        act = {**scope, "event": "act"}
        result = {**who, "event": "executor_result", "phase": "final_answer", "text": "Instructions"}
        reads = [self.command(p, **who) for p in files]

        def issues(*events):
            return self.run_trace(*events)["by_executor"]["worker"]["order_findings"]

        self.assertEqual(issues(direct, *reads, act, result), [])
        for i, path in enumerate(files):
            missing = issues(direct, *reads[:i], *reads[i + 1:], act, result)
            self.assertIn(f"Missing complete source before act: {path}", missing)
            self.assertIn(f"Missing complete source before return t: {path}", missing)
        for invalid in (assignment, {**assignment, "kind": "indexed"}, {**direct, "contract": self.task},
                        {**direct, "kind": "unknown"}, {**direct, "phase": ""}):
            findings = issues(invalid, *reads, act, result)
            self.assertIn("Unverified action assignment", findings)
            self.assertIn("Unverified assignment for returned turn: t", findings)
        self.assertTrue(issues(direct, self.command(self.task, **who), *reads, act, result))

    def test_read_authority_is_fixed_when_the_command_starts(self):
        assignment = {"event": "assignment", "executor": "worker", "invocation": "i",
                      "phase": "initial", "contract": self.task, "configuration": ["principles.md"]}
        for name in ("principles.md", self.task):
            with self.subTest(name=name):
                start = self.command(name, event="started", executor="worker", call_id="read")
                end = {**start, "event": "completed"}

                def issues(*events):
                    return self.run_trace(*events)["by_executor"]["worker"]["order_findings"]

                self.assertTrue(issues(start, assignment, end))
                self.assertFalse(issues(assignment, start, {**assignment, "contract": "other",
                                                          "configuration": []}, end))

    def test_live_returns_require_recipient_evidence_before_the_result(self):
        from run_workflow_skillopt import WorkflowReplay

        def failures(*records):
            replay = WorkflowReplay(None, [], "")
            replay.usage.routing, replay.usage.commands_by_turn, replay.usage.input_tokens = [], [], 0
            commands = [self.command(self.entry), self.command("principles.md"), *records]
            replay.record_turn([], {"request": "test"}, (["done"], 1, commands), self.workspace)
            return replay.usage.routing[0]["failures"]

        who = {"executor": "worker", "turn": "t1"}
        packet = {**who, "event": "executor_input", "text": (self.skill / self.task).read_text()}
        result = {**who, "event": "executor_result", "phase": "final_answer", "text": "Result"}
        complete = {**packet, "text": packet["text"] + (self.skill / "principles.md").read_text()}
        read = self.command("principles.md", **who)
        scope = {**who, "event": "assignment", "invocation": "i", "phase": "initial",
                 "contract": self.task, "configuration": ["principles.md"]}
        self.assertEqual(failures(packet, {**result, "phase": "commentary"}), [])
        for events in ((packet, result, complete), ({**complete, "executor": "other"}, packet, result),
                       (complete, {**who, "event": "context_compaction"}, result)):
            self.assertTrue(any("principles.md" in item for item in failures(*events)))
        self.assertEqual(failures(scope, complete, result), [])
        self.assertEqual(failures(scope, packet, read, result), [])
        self.assertTrue(failures({**scope, "turn": "t0"}, complete, result))
        pointers = {**packet, "text": self.task + " principles.md"}
        gaps = failures(pointers, self.command(self.task, **who), read, result)
        self.assertTrue(any("Unverified" in item for item in gaps))
        self.assertFalse(any("Owning entry not read" in item for item in gaps))

    def test_jsonl_child_is_not_an_operator_answer(self):
        from workflow_read_trace import command_events

        events = [{"type": "thread.started", "thread_id": "parent"}]
        for actor in ("child", "parent"):
            events.append({"type": "item.completed", "thread_id": actor, "turn_id": "t",
                           "item": {"type": "agent_message", "phase": "final_answer", "text": actor}})
        records = list(command_events(events))
        self.assertEqual([r["text"] for r in records if r["event"] == "assistant_message"], ["parent"])
        self.assertEqual(records[0], {"event": "executor_result", "executor": "child", "turn": "t",
                                      "phase": "final_answer", "text": "child"})
        trace = self.run_trace(*records)["by_executor"]["child"]
        self.assertIn("Missing complete source before return t: principles.md", trace["order_findings"])

    def test_unverified_role_preserves_unconditional_rule_order(self):
        send = {"event": "collaboration", "call": {"id": "s", "tool": "spawnAgent", "status": "completed",
                "receiverThreadIds": ["worker"], "prompt": self.task + " principles.md " + self.config}}
        paths = [self.task, "principles.md", self.config]
        reads = [self.command(p, executor="worker") for p in paths]
        for receipt in [send, {"event": "executor_input", "executor": "worker", "turn": None,
                              "text": send["call"]["prompt"]}]:
            trace = self.run_trace(receipt, *reads)["by_executor"]["worker"]
            self.assertTrue(trace["order_findings"])
            self.assertTrue(all("Unverified" in issue for issue in trace["order_findings"]))
            child = self.command("rules/ui/verification.md", executor="worker")
            self.assertIn("Owning entry not read before child: rules/ui.md → rules/ui/verification.md",
                          self.run_trace(receipt, child)["by_executor"]["worker"]["order_findings"])

    def test_workflow_operations_have_different_entry_conditions(self):
        from workflow_read_trace import EXECUTION, RESUMPTION, ROUNDS

        entry, execute, resume, rounds = map(self.command, (self.entry, EXECUTION, RESUMPTION, ROUNDS))
        for event, needs in (("prepare", [execute]), ("accept", [execute]),
                             ("reconcile", [resume]), ("register_wait", [execute, resume]),
                             ("dispatch", [execute, resume, rounds])):
            action = {"event": event, "paired": event == "dispatch", "deferred": event == "dispatch"}
            self.assertEqual(self.run_trace(entry, *needs, action)["order_findings"], [])
            for missing in needs:
                partial = [read for read in needs if read is not missing]
                self.assertTrue(self.run_trace(entry, *partial, action)["order_findings"])

    def test_both_collectors_keep_executor_and_command_identity(self):
        from workflow_read_trace import command_events

        item = {"id": "3", "type": "command_execution", "command": "cat " + str(self.skill / self.entry)}
        events = [{"type": "item.started", "item": item},
                  {"type": "item.completed", "item": {**item, "exit_code": 0,
                   "aggregated_output": (self.skill / self.entry).read_text()}}]
        start, finish = command_events(events)
        self.assertIn(self.entry, self.run_trace(start, finish)["available"])
        bad = self.run_trace(start, {**finish, "executor": "child"})
        self.assertNotIn(self.entry, bad["available"])
        self.assertTrue(bad["by_executor"]["child"]["order_findings"])
        self.assertTrue(bad["order_findings"])

    def test_order_is_enforced_without_case_read_expectations(self):
        from run_workflow_skillopt import WorkflowReplay

        replay = WorkflowReplay(None, [], "")
        replay.usage.routing = []
        replay.usage.commands_by_turn = []
        replay.usage.input_tokens = 0
        result = (["ok"], 3, [self.command(self.task), self.command(self.index, executor="worker")])
        replay.record_turn([], {"request": "test"}, result, self.workspace)
        failures = replay.usage.routing[-1]["failures"]
        self.assertTrue(any(item.startswith("main:") for item in failures))
        self.assertTrue(any(item.startswith("worker:") for item in failures))
        replay.record_turn([], {"request": "another"}, (["ok"], 2, []), self.workspace)
        self.assertIn("Required full read not verified: workflow.md", replay.usage.routing[-1]["failures"])
