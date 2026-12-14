# Workflow operator interface

Compose the components selected for the current message. Apply the effective
project format within its scope. Use the route, decision status and evidence
supplied by the workflow. In a progress
graph, an approval request or a final answer, express the supplied state as
it stands.

Read the complete [Workflow Progress Graph](ui/progress-graph.md) or
[Scenario Comparison](ui/scenario-comparison.md) component when Workflow selects
it. The following components use the supplied state directly.

## Waiting status

Use when the state identifies a pending prerequisite or interrupted action.
Name the affected subject or revision, what is waiting and which event or
recovery allows it to resume. For an inaccessible source, show its exact
path, cause and dependent work. Show relevant independent results and place
`HEAD` at the prerequisite when the message addresses the waiting branch.
For an isolated round, show the current pass and revision, each branch's
status, and what would resume a missing branch. Preserve the privacy of
unreturned work.
For an evidence-dependent action, show assessment completion, the exact
remaining readiness condition and any separate permission or attempt wait.

## Interview

Show the supplied understanding, the missing fact and why it matters.
Present a concise question in the operator's vocabulary. For a question
draft label it as a draft. On return show changed assumptions and remaining
uncertainty. In a comparison keep labels neutral, show the supplied pair
under common conditions and record the participant's own observation.

## Decision request

Use when the workflow supplies a scoped request for an operator choice or
approval. Before each question show its exact subject, scope, exclusions,
revision or direction, material gaps and consequences, including refusal.
Keep independent options separately answerable and protect private replies.
Omit empty decision sections when no reply is needed. Show the affected scenario or contract, rationale,
viable alternatives, consequences and findings needed for this round.
Make the complete current proposal and its supporting evidence reachable.
State the dependent action or decision that awaits the reply.

For a first architecture proposal, include the [Architecture delta](ui/architecture-delta.md) when a change of dependency, boundary or responsibility affects the decision.

## Revised proposal

Use for a further agreement round with the differences from the last
version supplied to the operator. Show the previous and current decisions
and material changes to scenarios, guarantees, contracts, owners, transition
conditions and proof. Surface the earliest affected decision, newly open
decisions, changes in review or approval validity and the action now needed.
Keep the complete current proposal reachable.

Include the [Architecture delta](ui/architecture-delta.md) when a changed relationship, boundary or responsibility affects the current decision.

## Review findings and handoff

Use when returning findings or presenting a review packet. Name the
reviewed subject and revision, link the complete candidate or proposal as
needed, and retain the supplied distinction among findings, proof gaps and
optional improvements. Show decisive evidence and unresolved material
differences. Identify outstanding independent review or approval when
the packet records one.
When a report has been checked in isolated rounds, show its completion and
any outstanding findings, proof or decisions for the candidate.

Use the [Review evidence summary](ui/review-evidence.md) for material candidate evidence. Use the [Architecture delta](ui/architecture-delta.md) when a relationship, boundary or responsibility affects the review.

## Status and result

Use the current facts, requested endpoint, observed evidence and its
limits. For a direct lookup or status, present the requested fact and its
limits. For a comparison, show the recommendation or remaining decision
with the decisive evidence and relevant uncertainty. When reporting an
actual change or effect, distinguish implemented, verified, pending and
external outcomes by the evidence supplied. Keep planned evidence distinct
from actual observations, and identify any pending condition with the
applicable revision or attempt.

Use the [Review evidence summary](ui/review-evidence.md) for material candidate evidence, including a requested fresh summary. Use plain text for a narrow lookup.
