# Workflow Progress Graph

Use the classified route through the requested endpoint, stage states,
active action or outstanding prerequisite, concurrent branches and any
newly reached or reopened result.

**Invariant:** show the Workflow Progress Graph as early as possible, in
the first user-facing message for which enough of the route and current
state is known to draw it. A brief acknowledgment or skill announcement may
precede the graph while the route is being established. Include the graph
in subsequent user-facing workflow messages.

Show the selected left-to-right Git-style path in a fenced `text` block.
Use `↴` and `↳` to wrap. Mark a route proposed while its scope or
endpoint is open.

- `●` Completed stage with a short bracketed result relevant to later work.
- `◆` Current stage. Label a paused stage `[Paused]` in the graph. Expand the
  addressed branch, including the full active nested workflow. Mark the exact
  action or blocking prerequisite with one `HEAD`. Show relevant completed
  actions and open choices. If a task name repeats, qualify the action or
  wait with its subject or needed result. Show other active branches compactly
  as concurrent.
- `○` Upcoming stage, named in order. Show the common future path while a
  choice is open, with its alternatives and conditions in the active branch.

For a blocking event that has yet to arrive, start the `HEAD` label with
`Awaiting` and include the event and its subject or revision. For example,
`Awaiting catalog sync confirmation for r8 (HEAD)`.

On transition, collapse the completed stage into its summary and expand the
current stage. Report the updated graph before starting the newly authorized
stage. State the next action, its owner and any required operator decision.
Mark a return with `↶` and explain its cause. Mark the reached endpoint with
`✓` in the final message. Keep each applicable documented stage distinct,
including when a stage needs more than one task.

Use these Product stage labels for the supplied route even when future
procedures remain unread.

| Needed result | Stage label |
| --- | --- |
| Current business basis | Business planning |
| Independent business review and decision on the current basis | Business review |
| Complete architecture plan | Architecture planning |
| Independent architecture review and decision on its current revision | Architecture review |
| Independent guarantee coverage and decision on the combined basis | Cross-cutting review |
| Implemented candidate and current evidence | Implementation |
| Review of the actual candidate and disposition of material findings | Change review |

```text
● Business planning [Export scope agreed] ── ● Business review [Basis approved] ↴

↳ ◆ Architecture planning ── ○ Architecture review
  ╰─ ◆ Compare export mechanisms (HEAD)
```
