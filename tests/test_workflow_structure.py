from pathlib import Path
import re
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
COMPASS = SKILLS / "engineering-compass"
LINK = re.compile(r"\]\(([^\s)]+)\)")


def local_links(source):
    for target in LINK.findall(source.read_text(encoding="utf-8")):
        path, _, _ = target.partition("#")
        if path and "://" not in path:
            yield (source.parent / path).resolve()


class WorkflowStructureTest(unittest.TestCase):
    def test_dispatch_index_covers_isolated_atomic_contracts(self):
        tasks = set((COMPASS / "workflow/tasks").glob("*.md"))
        index = set(local_links(COMPASS / "workflow.md"))
        self.assertEqual(len(tasks), 13)
        self.assertEqual({path for path in index if path.parent.name == "tasks"}, tasks)
        for task in sorted(tasks):
            with self.subTest(task=task.name):
                content = task.read_text(encoding="utf-8")
                self.assertEqual(re.findall(r"^## (.+)$", content, flags=re.MULTILINE),
                                 ["Use when", "Requires", "Produces", "Procedure"])
                self.assertTrue(set(local_links(task)).isdisjoint(tasks))
                self.assertFalse(any(other.stem in content for other in tasks - {task}))

    def test_setup_traverses_the_workflow_and_installed_markdown_links_resolve(self):
        workflow = COMPASS / "workflow.md"
        classifier = COMPASS / "workflow/classifiers/request.md"
        operator_ui = COMPASS / "workflow/ui.md"
        audit = SKILLS / "engineering-compass-setup/local-rules-audit.md"
        self.assertIn(workflow, local_links(audit))
        self.assertIn(COMPASS / "context-map.md", local_links(audit))
        self.assertIn(classifier, local_links(workflow))
        self.assertIn(operator_ui, local_links(workflow))
        progress_graph_owners = [
            path for path in (workflow, classifier, operator_ui)
            if "## Workflow Progress Graph" in path.read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual(progress_graph_owners, [operator_ui])
        self.assertEqual(list((COMPASS / "workflow/classifiers").glob("*.md")), [classifier])
        agents = set((COMPASS / "workflow/agents").glob("*.md"))
        self.assertEqual({path for path in local_links(classifier) if path in agents}, agents)
        self.assertEqual(len(agents), 3)
        self.assertFalse((COMPASS / "rules/product/workflow-stages").exists())
        for source in SKILLS.rglob("*.md"):
            if source.parent == SKILLS / "engineering-compass-update/migrations":
                # Published migration links resolve in the introducing release.
                continue
            for target in local_links(source):
                with self.subTest(source=source.relative_to(SKILLS), target=target):
                    self.assertTrue(target.exists())
                    if source.is_relative_to(COMPASS / "rules"):
                        self.assertFalse(target.is_relative_to(COMPASS / "workflow"))
