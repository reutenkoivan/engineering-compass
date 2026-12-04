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

Check the prerequisite against the exact target before acting. Use the
owning contract to perform and confirm the allowed effect. Reconcile an
uncertain attempt at its owner. An effect confirmed for that attempt is its
result. Where the outcome remains unknown, return that uncertainty before
any retry decision.
