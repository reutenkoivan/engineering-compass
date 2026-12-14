# Engineering Compass

Engineering Compass helps Codex plan, implement and verify engineering changes.
Its coordinator builds a [dynamic workflow](skills/engineering-compass/workflow.md)
from the requested outcome, the available evidence and what the user has
authorized.

## How Compass works

The **coordinator** works backward from the user's goal, reuses valid results
and finds the next missing prerequisite. A lookup can end at its source.
A small authorized change can use a local action and its check. When a
specialized result is needed, the coordinator assembles a task assignment.

![The coordinator selects a task by outcome and rules by impact. Inside the executor, the task uses its contract, inputs and rules to do the work. The coordinator checks the result, advances ready branches and rechecks blocked ones when the missing input arrives.](docs/engineering-compass-workflow.svg)

### What the executor receives

| Part of the assignment | How the coordinator selects it | How the task uses it |
| --- | --- | --- |
| **Task contract** | Match the missing result in the [task index](skills/engineering-compass/workflow/tasks.md). | Follow the procedure and produce the specified output. |
| **Inputs** | Gather current facts, prior results, decisions, scope and permissions for this step. | Work on the identified revision within the authorized limits. |
| **Rules** | Use the [Context Map](skills/engineering-compass/context-map.md) to select rules by the action and its consequences. | Apply them as task configuration alongside [Principles](skills/engineering-compass/principles.md). Project instructions take precedence in a conflict. |

The coordinator specifies where to stop and selects a local or delegated
[executor](skills/engineering-compass/workflow/coordinator/execution.md#select-an-executor).
The executor runs the task. **The task performs the analysis or change**
and returns its result, evidence and gaps. The same task can use different
rules in different contexts.

### How the workflow adapts

The coordinator [checks each return](skills/engineering-compass/workflow/coordinator/execution.md#accept-results-and-resume)
against the assignment and decides which steps can use it. Tasks never call
one another. A missing prerequisite pauses only the affected branch.
Independent work continues. A [matching event](skills/engineering-compass/workflow/coordinator/resumption.md#reconcile-an-event)
triggers a fresh check of the inputs and permissions. The coordinator reports
the supported outcome and any remaining limits.

## Install the Codex plugin

Add the GitHub marketplace and install Engineering Compass. The plugin includes
the Compass, Setup, and Update skills.

```sh
codex plugin marketplace add reutenkoivan/engineering-compass --ref release
codex plugin add engineering-compass@engineering-compass
```

To test from a local checkout, use `codex plugin marketplace add /path/to/engineering-compass`
in the first step. In the desktop app, choose the Engineering Compass marketplace
in the Plugins Directory and install the plugin. Start a new chat after installation.

Compass is available globally after installation. Codex can select it for
engineering tasks from its description.

## Reconcile project rules

Invoke `$engineering-compass:engineering-compass-setup` from the repository
whose rules you want to review. A standalone installation exposes
`$engineering-compass-setup`. The
[Setup procedure](skills/engineering-compass-setup/setup.md) audits the
project's current rules against all installed Compass rules and applies
the agreed project edits after review. Project rules stand on their own.

## Update the global installation

**Upgrading to 0.8.0 from an earlier release.** Before invoking the installed
Update, use the [release map](skills/engineering-compass-update/release-map.md)
in the verified incoming package. Preserve the previous version, snapshot
and open work. The four migrations belong to one upgrade.

1. Preserve [unfinished recommendations and reviews](skills/engineering-compass-update/migrations/reconcile-isolated-workflow-reviews.md#before-the-first-refresh-across-080).
2. Retain the evidence and affected actions for [dependent assessments](skills/engineering-compass-update/migrations/reconcile-dependent-evidence-assessments.md).
3. Follow the [coordinator migration](skills/engineering-compass-update/migrations/reconcile-workflow-coordinator.md#before-the-first-refresh-across-080) for open work and pending events.
4. Preserve affected roles, consumers and decisions under the [supported paths migration](skills/engineering-compass-update/migrations/reconcile-supported-paths.md).

Invoke `$engineering-compass:engineering-compass-update`. A standalone
installation exposes `$engineering-compass-update`. Update follows the
[global refresh procedure](skills/engineering-compass-update/bundle-refresh.md)
to synchronize with one `release` snapshot and verify the installed package.

After the upgrade to 0.8.0, give the newly installed Update both actual
versions and snapshot references in a fresh session. Request the post-refresh
handoff to check the transition without refreshing again.

If an existing project still has a Compass binding in its instructions,
run Setup explicitly in that project to follow the
[legacy policy migration](skills/engineering-compass-update/migrations/reconcile-project-policy.md).

When moving to 0.7.0, see the [release migration](skills/engineering-compass-update/migrations/reconcile-v0-7-0-practices.md)
for affected scopes. An affected rule or binding can live in nested instructions
even when the root has no Compass binding. Run Setup explicitly in the affected
project after Update verifies the global installation. Review the exact local
policy changes before applying them. A self-contained policy with no material
conflict requires no project migration.
