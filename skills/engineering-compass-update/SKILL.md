---
name: engineering-compass-update
description: On explicit request, synchronize and verify the global Engineering Compass installation.
---

# Engineering Compass update

Run on an explicit Update request. Follow the
[global refresh procedure](bundle-refresh.md) to synchronize and verify
the active installation against one `release` snapshot.

After verification, report the actual installed version and snapshot. Check
the effective instructions for the current project scope, including scoped
instructions when the root has no Compass binding. When the verified installed
package provides the [0.7.0 migration record](migrations/reconcile-v0-7-0-practices.md),
show it on an upgrade across 0.7.0 or when the scoped instructions depend on
affected Compass routes. If the current scope has an affected binding or a
material policy difference, offer explicit Setup in a fresh session. For self-contained, aligned instructions,
report the installation result without a project migration requirement.

For earlier project bindings, follow the [historical policy handoff](migrations/reconcile-project-policy.md#handoff-from-earlier-update).
For a rollback, report the actual version and the Setup that it provides.
Update confirms the global installation. Project policy edits require their
own explicit Setup request and approval.
