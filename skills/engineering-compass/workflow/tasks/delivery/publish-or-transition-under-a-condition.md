# Publish or transition under a condition

## Use when

A publication, handoff or transition depends on a condition for an exact target.

## Requires

Target identity, governing conditions, and a canonical source of target state.
For reconciliation, require the original attempt identity and authority to
observe its effect. For a new attempt, require current action authorization
and satisfied governing conditions. A repeat also requires evidence supporting
a permitted retry under the owning contract.

## Produces

The confirmed resulting state, or the outstanding condition or uncertainty
that prevents confirmation, tied to the target and attempted action.

Include source and rule revisions actually used, limits and outstanding inputs.

## Procedure

Reconcile an uncertain prior attempt at its owner using its original identity.
An effect confirmed for that attempt is its result. Return uncertainty
for unknown status or a result from a different attempt, even at the same
revision. A new attempt requires confirmation that the original effect is
absent and that the owning contract permits retry. A general retry-safety
flag alone is insufficient.

Local edit authority alone cannot authorize delivery. Recheck the
permitted actor, environment, payload and recipient even for a delegated
attempt. Recovery also needs current authority. Return uncovered effects
to the coordinator without issuing an attempt.
Check the governing condition for the exact target, candidate and active
authorization immediately before issuing an attempt. When evidence sufficiency
is a separate prerequisite, match the accepted assessment to the current
guarantee, proof criterion, target, basis and evidence. Require the verdict the
condition specifies. Recheck the remaining prerequisites and authority. For
concurrent writes, apply the [Effects rule](../../../rules/integrations/effects.md)
at the owner boundary and pass the exact required condition, including proof
or criterion identity when mutable and part of that condition. Stop and report the gap
when a necessary atomic guard is unavailable. Use a new identified attempt
within the current scope and follow the owning contract to perform and
confirm the effect. Record the owner's observed result or reconcile an
uncertain outcome under the same attempt identity.
