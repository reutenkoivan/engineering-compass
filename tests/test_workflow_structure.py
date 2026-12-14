"""Check the transition layout independently of the runtime index."""

from collections import Counter
import json
from pathlib import Path
import re
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
COMPASS = SKILLS / "engineering-compass"
FLOW = COMPASS / "workflow"
ENTRY = COMPASS / "workflow.md"
AUDIT = SKILLS / "engineering-compass-setup/local-rules-audit.md"
LINK = re.compile(r"\]\(([^\s)]+)\)")
GROUPS = {
    "discovery": (
        "establish-working-basis",
        "interview-operator",
        "jobs-to-be-done",
        "establish-business-basis",
        "investigate-and-compare-options",
    ),
    "behavior": (
        "user-scenarios",
        "state-transition-map",
        "ui-transitions",
        "behaviour-routes",
    ),
    "planning": (
        "prepare-or-revise-change-plan",
        "prepare-architecture-plan",
    ),
    "design": (
        "brainstorming",
        "ui-attention",
        "ui-design",
        "visual-profile",
    ),
    "assessment": (
        "assess-change-impact",
        "zero-friction-analysis",
        "ui-critique",
        "visual-ab-testing",
        "conduct-independent-review",
        "assess-guarantee-coverage",
        "verify-actual-result",
        "review-change",
    ),
    "coordination": (
        "prepare-review-packet",
        "request-operator-decision",
    ),
    "delivery": (
        "ui-handoff",
        "implement-approved-change",
        "publish-or-transition-under-a-condition",
    ),
}
FLAT = {
    "assess-guarantee-coverage.md",
    "conduct-independent-review.md",
    "establish-business-basis.md",
    "establish-working-basis.md",
    "implement-approved-change.md",
    "investigate-and-compare-options.md",
    "prepare-architecture-plan.md",
    "prepare-or-revise-change-plan.md",
    "prepare-review-packet.md",
    "publish-or-transition-under-a-condition.md",
    "request-operator-decision.md",
    "review-change.md",
    "verify-actual-result.md",
}
TASKS = {FLOW / "tasks" / group / (slug + ".md")
         for group, names in GROUPS.items() for slug in names}
PROCEDURES = {FLOW / "coordinator" / name for name in
              ("execution.md", "resumption.md", "isolated-rounds.md")}
POINTERS = {
    FLOW / "classifiers/request.md": "../../workflow.md#choose-the-next-action",
    FLOW / "execution.md": "coordinator/execution.md",
    FLOW / "events/re-entry.md": "../coordinator/resumption.md",
    FLOW / "isolated-rounds.md": "coordinator/isolated-rounds.md",
    **{FLOW / "tasks" / task.name: f"{task.parent.name}/{task.name}"
       for task in TASKS if task.name in FLAT},
    **{FLOW / "agents" / name: "../coordinator/execution.md#select-an-executor"
       for name in ("architecture-code.md", "product-behavior.md", "testing-evidence.md")},
}
COMPATIBILITY = set(POINTERS) | {FLOW / "design-systems.md"}
UPDATE = SKILLS / "engineering-compass-update"
# Validation lands before the package. Keep checking the published layout
# through the transition even when a required candidate file disappears.
VERSION = tuple(map(int, json.loads((SKILLS.parent / "plugin.json").read_text())["version"].split(".")))
PRE_COORDINATOR = VERSION == (0, 7, 0)
WORK_ORDERS = VERSION >= (0, 9, 0)
ORDER_OWNER = FLOW / "coordinator/work-orders.md"
ORDER_MIGRATION = UPDATE / "migrations/reconcile-work-orders.md"
WORKFLOW_MIGRATIONS = (
    "reconcile-isolated-workflow-reviews.md",
    "reconcile-dependent-evidence-assessments.md",
    "reconcile-workflow-coordinator.md",
    "reconcile-supported-paths.md",
)
ACTIVE_MIGRATIONS = {UPDATE / "migrations/reconcile-v0-7-0-practices.md"}
if not PRE_COORDINATOR:
    ACTIVE_MIGRATIONS.update(UPDATE / "migrations" / name for name in WORKFLOW_MIGRATIONS)


if WORK_ORDERS:
    PROCEDURES.add(ORDER_OWNER)
    ACTIVE_MIGRATIONS.add(ORDER_MIGRATION)


def local_links(source):
    for target in LINK.findall(source.read_text(encoding="utf-8")):
        path, _, _ = target.partition("#")
        if path and "://" not in path:
            yield (source.parent / path).resolve()


def anchor_ids(source):
    text = source.read_text()
    headings = re.findall(r"^#+ (.+)$", text, re.M)
    return {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings} | set(
        re.findall(r'<a id="([^"]+)"', text))


def mentions_contract(text, task):
    # Include display titles with articles and IDs split by Markdown or wrapping.
    text = LINK.sub("]", text)  # Link destinations are checked separately.
    normalized = re.sub(r"[^a-z0-9]+", " ", text.lower())
    names = (task.stem.replace("-", " "), task.read_text().splitlines()[0][2:].lower())
    return any(f" {name} " in f" {normalized} " for name in names)


class WorkflowStructureTest(unittest.TestCase):
    def test_dispatch_index_covers_isolated_atomic_contracts(self):
        if PRE_COORDINATOR:
            tasks = {FLOW / "tasks" / name for name in FLAT}
            self.assertEqual(set((FLOW / "tasks").rglob("*.md")), tasks)
            self.assertEqual(set(local_links(ENTRY)) & tasks, tasks)
            for task in tasks:
                content = task.read_text()
                self.assertEqual(re.findall(r"^## (.+)$", content, re.M),
                                 ["Use when", "Requires", "Produces", "Procedure"])
                self.assertTrue(set(local_links(task)).isdisjoint(tasks))
                self.assertFalse(any(other.stem in content for other in tasks - {task}))
            return
        section = ENTRY.read_text().split("## Task index\n", 1)[1].split("\n## ", 1)[0]
        self.assertEqual(LINK.findall(section), ["workflow/tasks.md"])
        sources = [p for p in (FLOW / "tasks").rglob("*.md") if p not in POINTERS]
        self.assertEqual(len(sources), len({p.name for p in sources}))
        self.assertEqual(set(sources), TASKS)
        index = FLOW / "tasks.md"
        self.assertEqual(len(re.findall("^## ", index.read_text(), re.M)), 7)
        self.assertEqual(Counter(p for p in local_links(index) if p.is_relative_to(FLOW / "tasks")),
                         Counter(TASKS))
        for task in sorted(TASKS):
            with self.subTest(task=task.name):
                content = task.read_text()
                self.assertEqual(re.findall(r"^## (.+)$", content, re.M),
                                 ["Use when", "Requires", "Produces", "Procedure"])
                self.assertTrue(all(p.is_relative_to(COMPASS / "rules") for p in local_links(task)))
                self.assertEqual([p.name for p in TASKS - {task} if mentions_contract(content, p)], [])

    def test_compatibility_is_complete_and_outside_new_routes(self):
        if PRE_COORDINATOR:
            classifier = FLOW / "classifiers/request.md"
            agents = {path for path in POINTERS if path.parent.name == "agents"}
            self.assertEqual(set((FLOW / "classifiers").glob("*.md")), {classifier})
            self.assertEqual(set((FLOW / "agents").glob("*.md")), agents)
            required = agents | {classifier, FLOW / "events/re-entry.md", FLOW / "design-systems.md"}
            self.assertLessEqual(required, set(local_links(ENTRY)))
            self.assertTrue(set(local_links(classifier)).isdisjoint(agents))
            return
        self.assertEqual(len(POINTERS), 20)
        self.assertTrue(COMPATIBILITY.issubset(set(local_links(AUDIT))))
        for path, target in POINTERS.items():
            self.assertTrue(path.read_text().startswith("# Compatibility only"), path)
            self.assertEqual(LINK.findall(path.read_text()), [target])
        active = TASKS | PROCEDURES | {FLOW / "tasks.md", FLOW / "ui.md"} | set((FLOW / "ui").glob("*.md"))
        self.assertEqual(set(FLOW.rglob("*.md")), active | COMPATIBILITY)
        self.assertEqual({p for p in (FLOW / "coordinator").rglob("*") if p.is_file()}, PROCEDURES)
        for path in active | {ENTRY, COMPASS / "SKILL.md"}:
            self.assertTrue(set(local_links(path)).isdisjoint(COMPATIBILITY), path)
        self.assertIn("workflow/coordinator/execution.md#select-an-executor", LINK.findall(ENTRY.read_text()))
        self.assertTrue(PROCEDURES.issubset(set(local_links(ENTRY))))

    def test_setup_traverses_the_workflow_and_installed_markdown_links_resolve(self):
        operator_ui = FLOW / "ui.md"
        self.assertIn(ENTRY, local_links(AUDIT))
        self.assertIn(COMPASS / "context-map.md", local_links(AUDIT))
        self.assertIn(operator_ui, local_links(ENTRY))
        owners = [p for p in (ENTRY, *FLOW.rglob("*.md"))
                  if "# Workflow Progress Graph" in p.read_text().splitlines()]
        self.assertEqual(owners, [FLOW / "ui/progress-graph.md"])
        self.assertEqual(set(local_links(operator_ui)), {
            FLOW / "ui/progress-graph.md", FLOW / "ui/scenario-comparison.md",
            FLOW / "ui/review-evidence.md", FLOW / "ui/architecture-delta.md",
        })
        for component in ("review-evidence.md", "architecture-delta.md"):
            self.assertIn(FLOW / "ui/review-visual-reference.html", local_links(FLOW / "ui" / component))
        self.assertEqual({p.name for p in local_links(AUDIT) if p.parent.name == "audit"},
                         {"commands-graph.md", "direct-dependencies.md"})
        self.assertFalse((COMPASS / "rules/product/workflow-stages").exists())
        for source in SKILLS.rglob("*.md"):
            if source.parent == UPDATE / "migrations" and source not in ACTIVE_MIGRATIONS:
                # Earlier migrations resolve their links in the introducing release.
                continue
            for reference in LINK.findall(source.read_text()):
                if "://" in reference:
                    continue
                path, _, anchor = reference.partition("#")
                target = (source.parent / path).resolve() if path else source
                with self.subTest(source=source.relative_to(SKILLS), target=reference):
                    self.assertTrue(target.exists())
                    if anchor and target.suffix == ".md":
                        self.assertIn(anchor, anchor_ids(target))
                    if source.is_relative_to(COMPASS / "rules"):
                        self.assertFalse(target.is_relative_to(FLOW) or target == ENTRY)

    def test_active_migrations_are_reachable_before_and_after_upgrade(self):
        # An older installed Update cannot know a new preservation step.
        for source in (SKILLS.parent / "README.md", UPDATE / "SKILL.md", UPDATE / "release-map.md"):
            with self.subTest(source=source):
                self.assertLessEqual(ACTIVE_MIGRATIONS, set(local_links(source)))

    def test_workflow_migrations_share_one_release_after_070(self):
        rows = [line for line in (UPDATE / "release-map.md").read_text().splitlines()
                if line.startswith("| `0.8.0` |")]
        if PRE_COORDINATOR:
            self.assertEqual(rows, [])
            return
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0].startswith("| `0.8.0` | `0.7.0` |"))
        self.assertEqual(LINK.findall(rows[0]), [f"migrations/{name}" for name in WORKFLOW_MIGRATIONS])

    def test_setup_can_reach_every_runtime_rule_and_workflow_resource(self):
        start = SKILLS / "engineering-compass-setup/SKILL.md"
        seen = set()
        pending = {start}
        while pending:
            source = pending.pop()
            seen.add(source)
            if source.suffix == ".md" and source.is_file():
                pending.update(path for path in local_links(source)
                               if path.is_relative_to(SKILLS) and path not in seen)
        expected = {path for path in COMPASS.rglob("*.md")}
        expected.add(COMPASS / "rules/ui/pattern-catalog.yaml")
        expected.add(COMPASS / "workflow/ui/review-visual-reference.html")
        self.assertEqual(expected - seen, set())

    @unittest.skipUnless(WORK_ORDERS, "candidate layout")
    def test_work_order_transition(self):
        import tempfile
        import shutil

        def verify(root):
            skill = root / COMPASS.name
            update = root / UPDATE.name
            owner = root / ORDER_OWNER.relative_to(SKILLS)
            migration = root / ORDER_MIGRATION.relative_to(SKILLS)
            self.assertTrue(owner.is_file() and migration.is_file())
            self.assertIn(owner, local_links(skill / "workflow.md"))
            self.assertIn(migration, local_links(root / "engineering-compass-setup/setup.md"))
            self.assertIn(migration, local_links(update / "release-map.md"))
            header = migration.read_text().split("```json\n", 1)[1].split("\n```", 1)[0]
            self.assertEqual(json.loads(header)["depends_on"], ["reconcile-workflow-coordinator.md"])

        verify(SKILLS)
        for path in (ORDER_OWNER, ENTRY, ORDER_MIGRATION):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp) / "skills"
                shutil.copytree(SKILLS, root)
                bad = root / path.relative_to(SKILLS)
                if path == ENTRY:
                    bad.write_text(bad.read_text().replace("workflow/coordinator/work-orders.md", "absent.md"))
                else:
                    bad.unlink()
                with self.assertRaises(AssertionError):
                    verify(root)

    @unittest.skipUnless(WORK_ORDERS, "candidate graph")
    def test_graph_uses_index_and_reports_corresponding_states(self):
        from workflow_progress import check_graph
        index = (FLOW / "tasks.md").read_text()
        examples = re.findall(r"```text\n(.*?)\n```", (FLOW / "ui/progress-graph.md").read_text(), re.S)
        planning, review = examples[:2]
        expected = dict(tasks=[
            ["●", "Establish working basis", "5 обмежень"],
            ["◆", "Assess change impact", "Аналіз залежностей (HEAD)"],
            ["○", "Prepare or revise change plan", ""],
        ], focus="Аналіз залежностей")
        self.assertEqual(check_graph(planning, index, expected), [])
        for bad in ["◆ Prepare", "○ Prepare the", "○ Other", ""]:
            self.assertTrue(check_graph(planning.replace("○ Prepare", bad), index, expected))
        expected = dict(tasks=[
            ["●", "Verify actual result", "35/35"],
            ["◆", "Conduct independent review", "Прийнято 1/2"],
        ], focus="Звірка висновку", required=["Раунд 2", "B у роботі"])
        self.assertEqual(check_graph(review, index, expected), [])
        for old, new in [("Verify actual", "Verify the actual"), ("1/2", "2/2"),
                         ("(HEAD)", ""), ("35/35", "(HEAD)"), ("B у роботі", "B завершено")]:
            self.assertTrue(check_graph(review.replace(old, new), index, expected))
