```json
{"depends_on": []}
```

# Reconcile legacy project policy

## Applicability

Use this record when a project still links to an Engineering Compass skill,
selects a named or vendored rules source, records an approved version,
revision, or rules tree, or uses a Compass-specific instruction to require
the package before ordinary work. Inspect the effective project
instructions and linked configuration for those bindings. An ordinary
project rule that happens to match Compass is outside this migration.

The target uses the global Compass skill for relevant work and the
project's own instructions for project policy. This record supersedes
the project binding and version-writing steps in
[record-approved-revision.md](record-approved-revision.md) and
[use-active-global-version.md](use-active-global-version.md).
Use those records as historical evidence without recreating the old
bindings. An installation that still needs the release channel follows the
[delivery migration](migrate-to-release-channel.md) for global setup.

## Handoff from earlier Update

This record also applies when an Update session started under an older
package and discovered this migration in the refreshed package. Verify
the installed snapshot before reporting completion. Finish that Update
without applying repository edits or writing a new project version.
Offer Setup in the selected project as a separate explicit invocation:

- Marketplace plugin: `$engineering-compass:engineering-compass-setup`
- Standalone Git installation: `$engineering-compass-setup`

Use the names from the active installation and ask for a fresh chat when
discovery still reflects the previous package. When the verified snapshot
predates this transition, report that version and which Setup the
installation makes available. Use this transition when the installed
package provides it.

## Prepare the project transition

In explicit Setup, read the effective working project instructions and
record the previous binding, rule source, and local policy before removing
references. Follow the binding to establish which rules came from Compass
and which the project owns.

- For an older version-based binding, use the proven previous package or
  the published snapshot identified by the recorded version. The original
  `0.3.0` [entry format](https://github.com/reutenkoivan/engineering-compass/blob/v0.3.0/skills/engineering-compass/adoption.md#root-entry)
  identifies its routing fields.
- For a revision-pinned binding, verify the recorded commit, approved ref,
  or vendored tree against the source it names. Read any needed old
  instructions from that verified source. Use the
  [release map](../release-map.md) to trace unknown historical versions.
  Keep old objects and copies available
  while other projects or links still depend on them.
- For a binding without proven provenance, inspect the actual routes.
  Show the operator any uncertainty that affects a policy or link
  decision before including it in the transition.

Use the [Setup audit and agreement procedure](../../engineering-compass-setup/setup.md#audit-and-agree)
for the complete comparison with the active installation. Include in the
proposal the exact Compass-specific selectors, version fields, and
operational links to remove. Preserve adjacent local rules, reasons, and
independent enforcement. Repoint a link to a local policy owner when it
still carries project meaning. Compare affected consumers before removing
an old route. Project rules stay in their existing owners and stand on
their own. Leave package copies, Git objects, and shared installations
available for separate cleanup.

## Verify the transition

Apply through [Setup verification](../../engineering-compass-setup/setup.md#apply-and-verify)
after the operator resolves all conflicts and agrees to the transition.
Check the effective project instructions for old Compass bindings, and
verify affected local policy links and mandatory checks. In a fresh Codex
session confirm that relevant work can use the globally installed Compass
with the project's local instructions.
