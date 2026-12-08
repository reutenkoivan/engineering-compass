# Classify a request or event

Package the current request, clarification, operator decision or returned
event for Workflow. Use a short record for a narrow lookup. For each linked
outcome keep its dependencies visible. Give independent outcomes separate
records where they can proceed independently.

## Structured request

| Field | Record |
| --- | --- |
| Needed result | Fact/status or contract lookup, current working/business basis, comparison, change/architecture plan, review/coverage assessment, handoff packet, decision request, verification, change, implementation, or conditional effect. Describe the exact deliverable or claim separately from this category. |
| Stop boundary | What the operator needs now, including whether planning, review, approval, execution or confirmation belongs to the request. A settled readiness fact is a status lookup. Whether evidence establishes readiness is verification. A request to carry out the transition is a conditional effect. Record ambiguous intent as unknown. |
| Subject and sources | Identifiable responsibility, affected consumers, revision or candidate, applicable source references, and the scope of known decisions and observations. |
| Authority | Requested and independently established read, execution and write scopes. Record exact approved basis, actor, condition and target for a dependent effect. Keep approval, permission and readiness separately identifiable. |
| Basis and uncertainty | Distinguish observed facts with provenance, accepted guarantees, assumptions, proposals, approvals and material unknowns. Identify open prerequisites and known causal consequences. |

## Structured event

Identify the subject, revision, event source, action or dispatch identity,
attempt, executor, input revisions and returned observation where available.
Carry the outstanding condition and original scope when known. An operator
decision identifies the exact proposal or choice it covers. Keep incomplete or
unmatched information visible for Workflow to reconcile.
