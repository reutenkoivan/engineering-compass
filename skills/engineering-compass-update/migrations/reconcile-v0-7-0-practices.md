```json
{"depends_on":["verify-structure-transition.md"]}
```

# Reconcile project rules with Compass 0.7.0

This record applies to a project policy or binding affected by the 0.7.0
transition. The Compass, Setup and Update entry points remain available.
Update verifies an installed package against a release snapshot. Project
policy changes happen through explicit Setup in a fresh session.

Check current effective instructions for the affected scope, including nested
instructions that refer to Compass even when the root has no binding. Compare
the effective previous rules, where available, with the verified installed
package. Consider changed applicability and decisions in the
[Context Map](../../engineering-compass/context-map.md), including Operations,
and in Workflow, including repeated task selection and evidence handoff.
Inspect policy and enforcement affected by UI behavior, retry outcomes,
delivery recovery and operational signals. Preserve valid project decisions.

When an affected binding or material policy difference is present, follow
[Setup's audit and agreement](../../engineering-compass-setup/setup.md#audit-and-agree).
Record the effective rules, conflicts and proposed changes. Project changes
require operator agreement on the concrete local policy and its affected
checks. Verify the local result at each affected owner, including an unaffected
scope or task where applicable. A self-contained policy with no conflict
requires no changes. Use the [historical handoff](reconcile-project-policy.md#handoff-from-earlier-update)
for earlier Update callers and their legacy bindings.
