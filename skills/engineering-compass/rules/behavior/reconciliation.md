# Behavior reconciliation

## Implementation and reconciliation

Use these criteria when verifying a defined Scenario and its established
guarantees as a standalone actual result. Initial inventory can establish
scope without asserting completeness. Resolve discovered discrepancies through
the work authorized for them.
For an agreed behavior change, the approved plan establishes the expected
target, and target MD identifies the guarantee for dependent implementation
and tests. Current checks on the actual implementation supply the proof for
reconciliation. Use the applicable contextual choices below for work on only
part of that basis.
Independent project evidence obligations remain effective. Identify the
affected Scenario and Checks and establish the accepted guarantee from its
canonical owner. Classify changes to Test or Todo evidence and assessments of
its sufficiency, including when Test files are unchanged. Defining, restoring,
or evaluating a semantic transition also affects its product guarantee,
including when a regression fix restores an agreed outcome.

Establish the starting state, agreed target, and affected guarantees. Compare the
actual change, including uncommitted changes, with that target. Expand through
causal consequences rather than file adjacency. Reconcile in both directions:

- Implementation → model: changed inputs, outcomes, conditions, transitions,
  and effects, including new behavior with no MD ID or declaration yet.
- Model → implementation: required guarantees and distinguished alternatives.
- Model → evidence: sufficient current evidence for affected guarantees, including
  Checks with no test found.
- Evidence → model: references, prerequisites, inputs, expectations, and actual
  observations match the claimed guarantee.

ID search, declaration collection, and green runs do not replace this semantic
comparison. Use proportional owner checks. Evaluate proof sufficiency for
affected guarantees, including effects beyond the directly changed node.

An **unhandled branch** means implementation changed while the testing model has
not yet been brought up to date. Incomplete investigation does not itself prove
staleness. Reconciliation can confirm that unchanged MD is current; a cosmetic
diff is unnecessary. Distinguish stale model, missing/insufficient automation,
failed execution, implementation defect, and unknown impact; they can coexist.

**Contextual choices:** target MD can intentionally precede implementation.
A behavior-preserving refactor may leave MD and evidence unchanged after
verification. A regression fix restores the agreed guarantee rather than
rewriting correct expectations to match the bug. A test-only edit still reviews
affected evidence. An MD-only edit distinguishes clarification from a new target
and does not silently expand into implementing the latter.

**Default:** report the reviewed scope, material changes or confirmed currency,
actual evidence, and remaining work in the task's existing result. For an open
item identify the guarantee/branch, known fact, uncertainty, and next action.
Do not add persistent run-status fields to Scenario MD. Completed analysis with
findings is not completed implementation.

Count unhandled branches only within an explicitly inventoried scope. Count unique
semantic branches by State, event/condition, and outcome, not test runs, IDs, or
environments. For missing MD, identify the nearest owner and omitted behavior
without inventing a branch-ID registry. If the inventory is incomplete, report
confirmed cases and the unknown remainder, not an exact total or zero. “No
unhandled branches” is limited to the named fully reconciled scope, not repository
coverage or proof of implementation correctness.
