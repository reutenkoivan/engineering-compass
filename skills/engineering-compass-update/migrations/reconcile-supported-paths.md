```json
{"depends_on":["reconcile-workflow-coordinator.md"]}
```

# Reconcile supported paths in Compass 0.8.0

Applies on upgrade across 0.8.0, to scoped policy or bindings that select
these rules or tasks, and to unfinished work depending on them.

## Before refresh

An earlier Update cannot discover this record. Use the
[release map](../release-map.md) from the verified incoming snapshot before
invoking the installed Update. Retain the exact previous version, verified
source and applicable project instructions. For affected open work follow
the [coordinator preservation procedure](reconcile-workflow-coordinator.md).
Include the role, entry, candidate or proposal, evidence, known consumers,
claims and unresolved effects as applicable. Preserve access restrictions.

## Handoff

After the old Update verifies the actual installation, supply the recorded
pair of versions and snapshot references to [Update](../SKILL.md) in a
fresh session for the post-refresh check. Confirm the installed record
against the actual snapshot. Reconcile affected work under the
[recovery conditions](../../engineering-compass/workflow/coordinator/resumption.md#resume-across-revisions).
Keep valid decisions, recheck changed inputs and rights, and reopen only
affected conclusions. A new rule grants no permission to repeat an effect.

## Check project fit

Compare applicable project instructions and enforcement with
[Principles](../../engineering-compass/principles.md), the
[Context Map](../../engineering-compass/context-map.md) and the
[task index](../../engineering-compass/workflow/tasks.md). Include local
overrides, delegated inputs and nested scopes even without a root binding.

- Check a private implementation change and its unchanged callers. The
  developer's next use should reach the policy owner without copying it.
  A verified spelling fix alone still needs no architectural study.
- Check a noninteractive command and an interactive keyboard path. Preserve
  permissions, meaningful status and safe recovery at every affected entry.
- A local rule that loads Documentation only for files can miss action
  prerequisites in conversational instructions. Compare that case with a
  simple status lookup. The latter needs no new route.
- Check preliminary impact with incomplete consumers and diagnosis from an
  initial sketch. Keep comparisons with a baseline and a workaround distinct.
  Neither result authorizes edits or requires a new stage.

Report actual scope, evidence and unresolved limits. Follow effective
project rules in conflicts. For a material gap or affected binding explain
the consequence and offer separate explicit Setup for the affected scope.
Keep aligned policy unchanged. Update never edits the project.
