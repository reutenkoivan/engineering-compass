# Engineering Compass

Engineering Compass routes web development work to the engineering rules that
apply, from defining product behavior to delivering and verifying changes.
The request classifier organizes the needed result, scope and authority.
[Workflow](skills/engineering-compass/workflow.md) chooses the path and sends
the applicable rules and current inputs to the executor.

## How Compass works

![Requests become structured inputs. Workflow selects a task or local action with the applicable rules, receives its result, and resumes waiting branches on matching events.](docs/engineering-compass-workflow.svg)

Ready branches can run an indexed task or an authorized local action.
Each result returns to Workflow for reconciliation with the current scope,
basis and evidence. A waiting branch resumes only on the event matching its
prerequisite, subject and attempt. Other ready branches can continue.

A task contract describes when to use the task, what it requires, how it runs,
and what it produces. Find the contract for a particular result in the
[task index](skills/engineering-compass/workflow.md#task-index).

Project instructions take precedence where they overlap with and conflict with
Compass rules.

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

Invoke `$engineering-compass:engineering-compass-update`. A standalone
installation exposes `$engineering-compass-update`. Update follows the
[global refresh procedure](skills/engineering-compass-update/bundle-refresh.md)
to synchronize with one `release` snapshot and verify the installed package.

If an existing project still has a Compass binding in its instructions,
run Setup explicitly in that project to follow the
[legacy policy migration](skills/engineering-compass-update/migrations/reconcile-project-policy.md).

When moving to 0.7.0, see the [release migration](skills/engineering-compass-update/migrations/reconcile-v0-7-0-practices.md)
for affected scopes. An affected rule or binding can live in nested instructions
even when the root has no Compass binding. Run Setup explicitly in the affected
project after Update verifies the global installation. Review the exact local
policy changes before applying them. A self-contained policy with no material
conflict requires no project migration.
