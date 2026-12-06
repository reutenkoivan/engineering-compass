from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from workflow_read_trace import assess_reads, rule_reads, trace_reads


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
