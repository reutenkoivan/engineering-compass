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

Collapse earlier stages to relevant results and name future stages in
order. Expand the current stage and the addressed nested route. Show the
other active branches alongside it. For each invocation use the **exact
link text** from the executor's Task index revision, even if the contract
heading differs. Under it give a short result, action or condition in the
operator's language. Disambiguate repeats by subject, revision, needed
result or short stable label. Attempts, replacements and streams stay
within their task.

- `●` Completed with a confirmed result. Keep failed, cancelled and
  uncertain invocations visible by name with explicit status and no
  success mark.
- `◆` Active. Put exactly one `(HEAD)` on the action or prerequisite
  addressed by this message. For a waiting branch use `[Paused]` there
  and start its focus line with `Awaiting`. Give the obstacle, owner
  and resumption event. Show worker state separately if different or
  unknown. Mark a received report pending acceptance until checked.
- `○` Selected and confirmed unstarted. Show any condition. Keep declined
  actions off the future path. A graph cannot authorize work. Use the
  available index without opening future contracts. For an unselected
  task show only the expected outcome. Describe local actions directly.

Use the supplied label and revision for direct assignments. If unavailable,
give the subject and flag the missing label. Never open an index solely
for display. For lost delivery or start confirmation retain the task name,
identify what is unknown and avoid claims of inactivity or worker pause.
After interruption the worker may still be running. Give the last verified
fact, who checks the original attempt against which source, what is missing
and why retry is blocked. Apply [delivery recovery](../coordinator/resumption.md#recover-delivery)
and retain independent results.

For The Sharpening Loop show revision, round, phase, accepted count out
of N for **this phase** and stream states. In a wait name every stream
and what would resume missing work. Omit private materials and internal IDs.
Give the consequence of an outstanding finding for the next decision.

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

Show any tasks that finished between messages by name and outcome before
collapsing their stage. Batch updates. Mention an attempt on resumption if
it changes understanding. Place necessary decisions beside the graph with
their bounds, risks and effects. Omit duplicate lists, overall percentages
and unsupported estimates. Wrap the route and context on narrow screens
while keeping full task names attached to states. Express important changes
and required actions in words so symbols and color are optional. If only
symbols differentiate states, add brief spoken equivalents such as
“completed”, “in progress” and “planned” in the operator's language.

## Examples

Planning a change, with the impact assessment in progress.

```text
● Дослідження ↴
↳ ◆ Планування ── ○ Рев’ю
  ├─ ● Establish working basis
  │    Визначено 5 обмежень
  ├─ ◆ Assess change impact
  │    Аналіз залежностей (HEAD)
  ╰─ ○ Prepare or revise change plan
```

Checking a synthesis after a separately requested link assessment.
Stream A is accepted and B is working on the current synthesis.

```text
● Планування [r2] ↴
↳ ◆ Рев’ю ── ○ Звіт
  ├─ ● Verify actual result
  │    Посилання · 35/35
  ╰─ ◆ Conduct independent review
       Раунд 2 · Звірка висновку (HEAD)
       Прийнято 1/2 · B у роботі
```
