---
name: engineering-compass-update
description: On explicit request, synchronize and verify the global Engineering Compass installation.
---

# Engineering Compass update

Run on an explicit Update request. For a post-refresh handoff in a fresh
session, confirm the recorded installation still matches the verified
snapshot under [Readback](bundle-refresh.md#readback). Use the preserved
previous and actual installed revisions for the checks below without
refreshing again. If either is uncertain, report the gap and evaluate known
bindings and open work without assuming a version crossing.

For a refresh, retain the exact starting version and snapshot. Before
switching, preserve affected work in [release map](release-map.md) order.
For the first four records below retain the 0.8.0 sequence.

- For open recommendations and reviews, follow the
  [isolated workflow review migration](migrations/reconcile-isolated-workflow-reviews.md#unfinished-invocations).
- For assessments and the actions that depend on them, apply the
  [dependent evidence migration](migrations/reconcile-dependent-evidence-assessments.md).
- For open invocations, decisions and pending events, follow the
  [coordinator migration](migrations/reconcile-workflow-coordinator.md).
- For affected roles, consumers and decisions, use the
  [supported paths migration](migrations/reconcile-supported-paths.md).
- For work across 0.9.0 and affected orders, permissions or active rounds,
  use the [work orders migration](migrations/reconcile-work-orders.md)
  from the verified incoming revision before switching.

Follow the [global refresh procedure](bundle-refresh.md) once to synchronize
and verify the active installation against one `release` snapshot.

After verification, report the actual installed version and snapshot.
Check effective instructions in scope, including nested ones. Use only
records present in the verified package.

- Show the [0.7.0 migration record](migrations/reconcile-v0-7-0-practices.md)
  on upgrade across 0.7.0 or when scoped instructions depend on its routes.
- On upgrade across 0.8.0, show its four migration records in order. Otherwise
  show each record that applies to local policy, bindings or unfinished
  work. Reconcile open records under the coordinator recovery conditions,
  follow the supported paths handoff and report the consequences of any gaps.
- On upgrade across 0.9.0 or for affected work, show the work orders
  record. Reconcile the complete event interval under its handoff rules
  before resuming any affected work.

For an affected binding or material policy difference, offer explicit Setup
in a fresh session. Self-contained, aligned instructions require no project
migration.

For earlier project bindings, follow the [historical policy handoff](migrations/reconcile-project-policy.md#handoff-from-earlier-update).
For a rollback, report the actual version and the Setup that it provides.
Update confirms the global installation. Project policy edits require their
own explicit Setup request and approval.
