```json
{"depends_on":["reconcile-v0-7-0-practices.md"]}
```

# Reconcile affected recommendation and review routes with Compass 0.8.0

This record applies when verified Compass 0.8.0 or later provides it and an
effective project binding or policy uses the affected routes, or a known open
invocation crosses activation. The installed
[Workflow](../../engineering-compass/workflow.md) selects the procedure for
new recommendations and reviews. The separate
[Product review and approval rules](../../engineering-compass/rules/product/review-and-approval.md)
govern the validity of review and approval on each basis.

A completed pre-activation review or approval remains usable to the extent
its recorded policy, scope and basis still apply. A dependent review begun
under the new rules can use those matching prerequisite results. Apply the
new procedure to a newly covered review or one reopened by a material
change or an approved migration. Count prior results only for the claims
their evidence supports.

## Before the first refresh across 0.8.0

An operator crossing 0.8.0 reads this record from the verified incoming
package before invoking an earlier installed Update. That entry runs the
refresh procedure it already has. Use the preservation step below while the previous
package and effective project rules are still available. Record an explicit
wait for a known open invocation when its previous inputs are unavailable.
After refresh, check the applicable recovery or new-round condition in the
verified installation.

## Unfinished invocations

Before replacing a discoverable package, preserve a recoverable record for
each known affected open invocation in the authorized scope. Record its
exact previous package snapshot, effective scoped project policy, identity,
attempt, candidate, basis, authority, accepted results with provenance,
and the expected resumption event. Identify verified, immutable sources
from which its required rules and inputs can be recovered. If an earlier
Update already replaced the package, recover these references from the
existing invocation record and verify the matching sources before resuming.

Resume under the previous policy while it remains applicable and all required
rules and inputs can be recovered and verified. Supply those exact inputs
to the next eligible executor and reconcile the resumption event using the
[workflow return procedure](../../engineering-compass/workflow/coordinator/resumption.md#reconcile-an-event).
When a required source is unavailable or policy applicability has changed,
record the missing condition and keep the invocation waiting for its
verified recovery or an explicitly authorized transition. For an authorized
transition, start a fresh round under the verified target policy on the
current basis. Carry matching facts and provenance forward and establish
the new review results under their own policy.

## Project policy

After global Update, a fresh invocation of the verified installed Update
can locate this record if an earlier Update entry performed the refresh.
For an affected binding or local policy, use an explicit
[Setup audit](../../engineering-compass-setup/setup.md#audit-and-agree)
in a fresh session. Find effective root and nested rules, including when
the root has no binding. Compare the previous effective scope with the
verified installed [Context Map](../../engineering-compass/context-map.md)
and Workflow. Check existing author-only or one-reviewer routes, review and
approval requirements, applicable project overrides, and any mandatory checks
that enforce them. Audit the full target scope and record the impact of an
unknown comparison if the previous effective policy cannot be established.

Use Setup to record each concrete local difference, resolve conflicts with
the operator and apply the agreed project changes with their affected checks.
For a self-contained policy that aligns in the affected scope, report the
comparison outcome. Apply the ordinary verified Update path for the global
package.

## Verification

For the release candidate, verify that installed Update and Setup discover
this record for an affected project and report an aligned self-contained
project without a migration requirement. Verify equivalent scope discovery
when only nested instructions are affected. Exercise an interrupted
invocation across activation with a recoverable prior policy and without
one. Check that eligible completed approvals can support a new dependent
review, and that a fresh or restarted review uses the exact applicable basis
and requires its own current results. For each changed project rule, verify
its effective scope, preserved local requirements and affected checks.
