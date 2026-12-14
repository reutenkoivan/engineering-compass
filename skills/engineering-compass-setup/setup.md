# Reconcile repository rules

Setup runs on explicit request. Use the working copy of the selected
repository and the global Compass package that supplies the invoked Setup.
Resolve the installed path and version from that package's `plugin.json`
above `skills/`. If installed through the Codex marketplace, confirm the
enabled package and installed location with `codex plugin list --json`.
For a global Git installation, confirm the checkout behind the discovered
skill. Use one verified package for the entire audit. Resolve an ambiguous
installation before comparing its rules.

## Audit and agree

1. Determine the affected local scope from its effective instructions, including
   nested owners even when the root has no Compass binding. Use the
   [release map](../engineering-compass-update/release-map.md) to identify
   the records for an affected previous package, binding or policy. Follow
   the [0.7.0 practices migration](../engineering-compass-update/migrations/reconcile-v0-7-0-practices.md)
   for its affected practices and the
   [0.8.0 workflow review migration](../engineering-compass-update/migrations/reconcile-isolated-workflow-reviews.md#project-policy)
   for affected recommendation and review routes. Follow the
   [dependent evidence migration](../engineering-compass-update/migrations/reconcile-dependent-evidence-assessments.md)
   when local policy uses a separate evidence assessment as an action prerequisite.
   Check the [coordinator migration](../engineering-compass-update/migrations/reconcile-workflow-coordinator.md#project-policy)
   for affected local routes, policy, bindings and unfinished work.
   Apply the [work orders migration](../engineering-compass-update/migrations/reconcile-work-orders.md)
   to affected instructions, checks, display formats and active orders.
2. If the project still binds itself to Compass, follow the
   [project policy migration](../engineering-compass-update/migrations/reconcile-project-policy.md)
   to identify the previous rule source and the exact binding to retire.
3. Follow the [full audit](local-rules-audit.md) to compare all current
   project rules with all installed Compass rules and identify every conflict
   and affected mandatory check.
4. Reading Workflow for comparison alone does not execute its procedures.
   For a new recommendation on an open conflict use the current coordinator
   or, on direct Setup, route that result through the same installed
   [Workflow](../engineering-compass/workflow.md). Require its checked
   synthesis before seeking the dependent decision. Reuse exact current
   decisions and preserve project precedence and transfer restrictions.
   When conflicts exist, use [conflict reconciliation](reconcile-conflicts.md)
   to collect the operator's decisions and prepare the local rule changes.
   Include removal of any legacy binding in the agreed transition. If the
   audit finds neither conflicts nor a legacy binding, report the result and
   finish without edits. New local safeguards require a separate policy order.

<a id="root-configuration-and-verification"></a>
## Apply and verify

If an earlier Update reaches this section through its verification link,
use the [migration handoff](../engineering-compass-update/migrations/reconcile-project-policy.md#handoff-from-earlier-update).
Project writes require an explicit Setup request and approval of the exact
local changes under the current audit. Include explicit permission for
recovery on failed verification, even for legacy removal alone. Specify
the exact regions, expected states and method for restoring only our own
edits from the verified prior content. Without required recovery authority
make no write.

Apply the agreed changes together once every conflict has a decision and
every mandatory check affected by the proposed changes can accept the result.
Recheck current authority, installed inputs and affected files immediately
before each write.
On unexpected changes stop and re-audit affected decisions.

Edit the existing project rule owners and the separately agreed legacy
binding. Keep unrelated text, rules, and user edits. Project instructions
stand on their own. Keep Compass selectors, rule-source links, version
markers, and audit rationale identifying Compass out of the resulting
project instructions.

Read back the effective policy and changed links. Confirm each decision is
reflected in the resulting text. Verify affected mandatory checks and scope,
including that removing a rule preserved neighboring requirements. If
verification fails, recheck the exact recovery grant and current state of
each region immediately before undo. Restore only separable authorized
edits with a guard against concurrent changes. Verify the recovered state.
On withdrawal or conflict preserve others' edits, skip any uncovered write
and report residual changes, verification and the condition for recovery.

## Design systems policy checks

When the reconciled policy changes Design systems routing, verify the
initial setup and an incremental task using an existing pattern. Resolve the
catalog, project UI profile, behavior owners, and affected consumers. If
shared routing changes, also exercise a headless task and a mixed UI and
operation task. Keep project-specific decisions and evidence with the
project's existing owners.
