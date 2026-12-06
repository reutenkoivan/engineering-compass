# Publish or transition under a condition

## Use when

A publication, handoff or transition depends on a condition for an exact target.

## Requires

Target identity, current authorization, governing conditions, and a canonical
source of target state. A repeat also requires the prior attempt identity and
evidence supporting a permitted retry under the owning contract.

## Produces

The confirmed resulting state, or the outstanding condition or uncertainty
that prevents confirmation, tied to the target and attempted action.

## Procedure

Check the governing condition for the exact target, candidate and active
authorization immediately before acting. Use a new identified attempt within
that scope. Record what the owner observes after the attempt. Use the
owning contract to perform and confirm the allowed effect. Reconcile an
uncertain attempt at its owner. An effect confirmed for that attempt is its
result. Issue a new attempt only when the owning contract confirms absence
of the matching attempt's effect and current authorization, prerequisites
and retry conditions all hold. A general retry-safety flag, exact revision
on another attempt, or unknown status leaves the original wait open. Return
the open condition without sending a new request.
