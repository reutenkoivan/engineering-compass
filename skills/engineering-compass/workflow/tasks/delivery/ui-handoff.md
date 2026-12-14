# UI handoff

## Use when

An approved design needs implementation-ready frames for all relevant states.

## Requires

An approved revision, applicable profile or approved local or neutral basis, scoped state inventory and behavior from a map or equivalent specification. Include relevant attention, paths, existing frames and applicable guarantees. Apply [handoff criteria](../../../rules/ui/design-system.md#shared-decisions-at-handoff).

## Produces

A versioned frame package with per-state coverage, approval status, references, unresolved checks and explicit gaps. Include the sources, decisions and revisions actually used, limits and open inputs.

## Procedure

Account for every in-scope state including waits, failures and recovery.
Reuse suitable frames by exact reference. Create missing frames within
approved decisions, identifying the source version for derivatives. Do
not infer approval of a derivative or invent missing behavior.

Trace coverage both ways through applicable states, transitions, paths,
frames and baseline. Include the actual reference to each applicable
canonical Scenario and Check revision. Check that guards, responses and
outcomes match those records. Explain inapplicability. Flag missing or
mismatched guarantees and decisions beyond the mandate.

When a [full UI map](../../../rules/ui/state-transition-maps.md#full-ui-map)
is required, verify its revision and coverage of the actual package,
including derivative frames and recovery. Record approval coverage and
outstanding proof for each changed frame. Return usable frames with exact
gaps for reuse. Claim completeness only with verified inventory, applicable
correspondence, current required coverage and decisions. Stop before
implementation.
