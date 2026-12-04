# Engineering Compass

Engineering Compass routes web development work to the engineering rules that
apply, from defining product behavior to delivering and verifying changes.
The request classifier selects atomic tasks for the requested result, and the
[workflow](skills/engineering-compass/workflow.md) dispatches them with the
required context.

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
engineering tasks from its description. Project instructions take precedence
where their requirements overlap with and conflict with Compass.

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
