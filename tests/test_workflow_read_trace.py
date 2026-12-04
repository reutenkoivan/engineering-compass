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
