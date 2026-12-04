# Classify a request or event

## Select a result

For a stand-alone fact or status, identify its canonical source. Answer
directly when the evidence and any stated condition settle the answer
and the request calls for reporting alone. Apply the effective project format. Escalate to the
full route when work must proceed, a rule must be interpreted, or deciding
the answer requires engineering judgment. A reported pending item alone
does not start work.

For a question about a stage's required outcome or approval, follow the
[Context Map rule tree](../../context-map.md#navigate-the-rule-tree) to the
governing rule. Stop once that rule answers the question.

For the full route, read the [principles](../../principles.md) before applying
engineering policy or rule levels.

1. **Invariant:** identify the requested endpoint, affected responsibilities, accepted
   guarantees and authorization. Use the [Context Map](../../context-map.md)
   to select rule owners for the current action and its known consequences. Establish
   available facts before asking the operator about missing intent. Keep
   linked outcomes together and independent outcomes on separate paths.
2. For a fact or status, use the narrowest canonical source and stop once it
   answers the question. Read a task contract for a question about that
   particular task's inputs, result or procedure. Performing a task
   activates its procedure and applicable rules.
3. Plan backward from each missing result. Match the most specific
   applicable task by subject, result and scope, then resolve its required
   inputs. Read the selected task in full after classification and before
   execution, even when its result is brief. Keep future tasks at the
   level of their names and governing conditions. Reuse ready results.
   A ready generic task preserves the prerequisites of the requested
   specific outcome.
4. For an authorized action without an index match, define its local
   result and verification. When a prerequisite repeats along the current
   search or all eligible sources are exhausted, identify the missing
   prerequisite. For a temporarily inaccessible required source, record its
   exact path, cause and dependent work. Pause that work, recover a proven
   reference or agreed source, then reassess it. Continue independent
   authorized work.

For Product semantics use the applicable Product validity rules to derive the
needed results. For example, a complete first architecture plan for a ready
business basis is a different endpoint from an approved plan or a verified
product change. Derive the full stage path from the required results and
established decisions. Map related atomic actions to the same stage when
they serve its result.

A request to prepare a plan for review ends when the complete plan is ready
for review. Include review or approval when requested or when required by a
later requested result.

## Select rules and inputs

Follow the rule tree. Match the current decision, action or check to the
conditions in the completed owner entry. Return the exact applicable
sources, including siblings already selected independently. Read those
sources in full, including exceptions, before dependent work. Reassess at
the nearest classifying owner when new facts reveal consequences.

For an architecture plan, select rules for the commitments the plan makes.
Ownership and interface boundaries, application state and lifecycle, and
application-owned failure, retry and effect semantics activate the relevant
Code detail. Provider-owned effects activate applicable Integration detail
as well. Select Testing detail when an observation, evidence boundary or
environment determines whether the planned proof can establish a guarantee.
Select Behavior detail for a change to a canonical Scenario or Check and
Documentation for substantive contract explanations. Record later work
with its owner and prerequisites so its details can be selected when ready.

Use canonical scenario, code, configuration and evidence owners. Read a
relevant Scenario whole. Follow affected consumers, shared resources and
neighboring outcomes as needed. For unclassified known facts, make the
routing gap explicit and resolve its ownership or local choice.

Use the recipient task's `Requires` to select material inputs. Carry the
requested result, scope and decisive facts, constraints, decision status,
and uncertainties. For bulky evidence provide an accessible reference to
the applicable revision or fragment and identify any required full read.
Preserve provenance and the distinction among observed fact, assumption,
proposal and approval. Reuse current inputs already available to that
executor. Resolve missing required inputs or mark the waiting condition.

## Select an executor

Test required independence and authority first. Before opening a review task
contract, determine whether an eligible reviewer separate from the author
is available to review the current candidate. When none is available,
select Prepare review packet as the sole task contract for the handoff.
Defer the Conduct independent review contract until an eligible reviewer
can take the current candidate. Keep review and dependent approval pending.

Otherwise use local execution when the current session can do the work
within scope and the extra context is proportionate. When specialized tools,
independent parallel work or a large investigation justify separation, consult
the matching profile for the required capability:

- [Product and behavior](../agents/product-behavior.md) for product outcomes,
  scenarios and guarantee changes.
- [Architecture and code](../agents/architecture-code.md) for design,
  contracts and implementation.
- [Testing and evidence](../agents/testing-evidence.md) for proof design,
  sufficiency and current verification.

Reuse an eligible executor with relevant, current context and tool access.
Provision a fresh executor when required isolation or a concrete advantage
justifies it. Compare incremental main-session context, handoff and rereads
with total work and latency. No fixed cost threshold applies. For a needed
independent reviewer, preserve the gate if delegation is unavailable.

Return the selected task or local action, exact scope, instruction sources,
inputs, executor and reason to the workflow. Also provide the route and its
state, including completed results, active action, its owner, concurrent
branches, outstanding prerequisites and decisions, and the requested endpoint.

## Select operator presentation

Apply the effective project format first. Select only components that
serve the current message within that format.

- Select Workflow Progress Graph for an explicit graph request or a live
  route with multiple steps or branches, a transition, or a prerequisite
  blocking a requested action. Once selected, carry it through that route.
- Select Scenario Comparison when comparing the same alternatives under
  different values of a decision input or requirement, including text-only
  comparisons. Return it with the route so Workflow reads the UI instructions
  before the first comparison or decision message with those inputs and evidence.
- Select the applicable component for an active decision, revised proposal,
  review findings or packet, or a wait on requested work.

Use plain text for a stand-alone fact, status or procedural lookup, and
for a stand-alone recommendation comparing options against one fixed
requirement. Return the selected components with the route.

## Re-enter on a result or operator input

Attach each external wait to its subject, revision and expected event. Reuse
an open matching wait when unrelated results arrive. A request for a decision
records the question and subject. Treat explicit operator approval of the
applicable revision as its own result.

Match returned evidence to the specific dispatch and attempt, executor,
subject, input revisions and source. Check author and reviewer identities
when independence applies. A late result from a cancelled or superseded
attempt leaves the current wait open. Reassess applicability to the current
basis. Retain valid unaffected facts and conclusions. A materially changed
basis reopens its dependent results, including the required review or approval.
Identify the earliest affected decision and integrate revisions into the
complete proposal. Make cancellation, retry and external effects follow the
applicable project and domain rules. For interrupted review, continue eligible
independent work. For unknown external outcomes, establish the matching
attempt's effect at its owner before deciding whether a retry is safe.
When the attempt's own effect is confirmed, complete it with the recovered
result. When ownership or effect remains uncertain, keep the wait open.
An effect from a different attempt cannot resolve that wait. After confirmed
absence, require current authorization, current prerequisites and the
applicable safe-retry conditions before issuing a new attempt.

For a further agreement round, use the last version supplied to the operator
as the comparison basis. Return the old and current affected decisions,
scenarios, guarantees, contracts, owners, transition conditions and proof,
newly open decisions, review or approval validity changes, the next action,
and the complete current proposal.

An explicit full Setup follows the separate audit scope and reaches every
owner, including normally conditional procedures and policy data.
