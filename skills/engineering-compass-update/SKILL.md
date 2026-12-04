---
name: engineering-compass-update
description: On explicit request, synchronize and verify the global Engineering Compass installation.
---

# Engineering Compass update

Run on an explicit Update request. Follow the
[global refresh procedure](bundle-refresh.md) to synchronize and verify
the active installation against one `release` snapshot.

After verification, check the current project's root instructions if
present. If they still carry a Compass binding and the installed package
provides the [project migration](migrations/reconcile-project-policy.md#handoff-from-earlier-update),
offer its explicit Setup invocation. For an older rollback target, report
the actual installed version and the Setup it provides.
