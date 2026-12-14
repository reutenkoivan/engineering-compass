# Prepare or revise a change plan

## Use when

A change needs coordination across responsibilities, contracts, transitions
or verification, or the only requested output is a proof plan.

## Requires

For proof alone use the guarantee, subject, scope and known environment
prerequisites. For a change use the outcome, affected scope, and enough of the working basis to identify
constraints. When revising, use the current proposal and changed facts or
decisions.

## Produces

A standalone proof plan with unresolved prerequisites, or a proposed change with its effect on owners, consumers and contracts,
transition, planned verification and remaining decisions. For each change
show required companions, exclusions, failure and recovery conditions,
and when the transition is complete. Map every consequence to its reason,
dependency and covering decision. Identify separately useful outcomes
in either direction and expose material gaps before the affected choice.

Include source and rule revisions actually used, limits and outstanding inputs.

## Procedure

Apply [proof criteria](../../../rules/testing/proof-environments.md). For
proof alone specify the methods, observations and prerequisites and stop
there without proposing a change or running tests. When checking a test
and its runner, separate their guarantees. Show which controlled defect
in the subject would violate the independent expectation and how that
specific failure would reach the caller. For a change continue.

1. Establish the current and target behavior, guarantees, owners, causal
   consumers and transition dependencies. Identify viable alternatives and
   compare their material consequences.
2. Plan the scoped transition, including conditions for activating the new
   contract or removing the old one. Name a responsible owner and prerequisite
   for deferred decisions and work.
3. Specify proof for each material guarantee using the same criteria.
4. For a revision, reconcile the complete proposal and downstream decisions
   with the changed basis. Return any missing fact that could alter viability,
   and keep readiness open until it is resolved.

For a splittable change, plan a thin path to one usable consumer outcome.
Saving and reading one field exercises the interface, API and storage.
A compatible migration can establish a prerequisite. When old and new
versions cannot coexist, plan the indivisible transition with joint proof. Among ready steps, prefer the one that resolves
the material uncertainty soonest and checks the affected guarantee.

For a causal experiment, set common eligibility before treatment, assignment
unit, changed condition, metric, side effects, sufficient sample and observation window, stop rule and
treatment of insufficient data up front. Keep experiment authority and
execution prerequisites. Check whether assignment and instrumentation support
the comparison and limit the conclusion when either is invalid.
