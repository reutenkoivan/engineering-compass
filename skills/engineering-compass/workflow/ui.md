# Workflow operator interface

Compose the components selected for the current message. Apply the effective
project format within its scope. Use the route, decision status and evidence
supplied by the workflow. In a progress
graph, an approval request or a final answer, express the supplied state as
it stands.

## Workflow Progress Graph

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
  actions and open choices. Show other active branches compactly as concurrent.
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

## Waiting status

Use when the state identifies a pending prerequisite or interrupted action.
Name the affected subject or revision, what is waiting and which event or
recovery allows it to resume. For an inaccessible source, show its exact
path, cause and dependent work. Show relevant independent results and place
`HEAD` at the prerequisite when the message addresses the waiting branch.

## Decision request

Use when the workflow supplies a scoped request for an operator choice or
approval. Present the question and the exact subject, scope and revision or
direction it covers. Show the affected scenario or contract, rationale,
viable alternatives, consequences and findings needed for this round.
Make the complete current proposal and its supporting evidence reachable.
State the dependent action or decision that awaits the reply.

## Scenario Comparison

Use when changing a supported input or assumption could change the
outcome, which option meets a requirement, or what needs to be verified.
Use the current question, subject and revision, fixed constraints, supported
input values and evidence. Label the starting setting as current or proposed.

1. Write one emphasized opening sentence that states the changed setting
   and its effect on the verdict. For an unverified verdict, put the decisive
   missing measurement in the main clause. Use the pattern **If [changed
   requirement], [option]'s verdict depends on the unmeasured [specific
   measurement].** Explain the starting setting in the next sentence. Keep
   fixed constraints visible and distinguish demonstrated compliance,
   failure and unknowns.
2. Put a labeled control for one decision-relevant input directly below
   the conclusion. Keep the other inputs steady. After the change, show
   the previous and current settings and explain why the conclusion
   changed or stayed the same.
3. Keep the evidence in a stable comparison table. Label each measured
   event and its conditions, and compare like observations under the same
   conditions. Use observed cases or a documented calculation. Identify
   estimates and unknowns in the relevant rows, with sources available
   for decisive evidence.

Use an available interactive surface for local scenario changes. Keep focus
on the control, use text to convey status and announce the updated
conclusion politely. In text-only messages, put the conclusion before the
comparison table. Show each alternative's verdict under both settings,
including verdicts that carry over. Use the same evidence and scope as the
interactive comparison.

Treat changed settings as exploration. On an explicit request to carry a
scenario forward, return its selected inputs and the subject and revision
to the workflow. Apply the usual decision and approval requirements.

## Revised proposal

Use for a further agreement round with the differences from the last
version supplied to the operator. Show the previous and current decisions
and material changes to scenarios, guarantees, contracts, owners, transition
conditions and proof. Surface the earliest affected decision, newly open
decisions, changes in review or approval validity and the action now needed.
Keep the complete current proposal reachable.

## Review findings and handoff

Use when returning findings or presenting a review packet. Name the
reviewed subject and revision, link the complete candidate or proposal as
needed, and retain the supplied distinction among findings, proof gaps and
optional improvements. Show decisive evidence and unresolved material
differences. Identify outstanding independent review or approval when
the packet records one.

## Status and result

Use the current facts, requested endpoint, observed evidence and its
limits. For a direct lookup or status, present the requested fact and its
limits. For a comparison, show the recommendation or remaining decision
with the decisive evidence and relevant uncertainty. When reporting an
actual change or effect, distinguish implemented, verified, pending and
external outcomes by the evidence supplied. Keep planned evidence distinct
from actual observations, and identify any pending condition with the
applicable revision or attempt.
