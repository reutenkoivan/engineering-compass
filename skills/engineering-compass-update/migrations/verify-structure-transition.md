```json
{"depends_on":["reconcile-project-policy.md"]}
```

# Verify the active structure transition

This release reorganizes the installed rule owners and workflow without changing
the global installation type. After Update, verify that the installed package
matches the chosen release snapshot, including moved and removed files. Review
the affected project owners if a repository binds instructions directly to a
path moved by this release, interprets old Workflow routes as local policy, or
otherwise depends on the older organization.

Use explicit Setup for affected project policy and verify effective project
precedence, routing and the project's required checks. Preserve a sufficient
self-contained project policy and its valid previous decision records. A
repository whose instructions remain self-contained needs no edits for this
transition.
