# Assess change impact

## Use when

A separate assessment of scope or consequences is needed, including when
the extent of a change is unclear or a shared update is under consideration.

## Requires

Identified change and baseline, applicable guarantees and materiality
criteria, known consumers and explicit gaps. For preliminary impact use
the proposal, even with incomplete coverage. For final impact use the exact
change revision. No prior proposal is needed to assess an actual change.

For UI compare against the effective profile or exact local or neutral basis
under the [scope criteria](../../../rules/ui/design-system.md#choose-the-scope).
Final UI impact requires the agreed surface revision.

## Produces

A scoped assessment of affected results, owners, consumers, guarantees
and decisions. For each affected guarantee name the concrete observation
that would verify it, on which consumers and under what conditions.
Include actual sources, decisions and revisions, limits and open inputs.

## Procedure

Trace differences through their owners to direct and indirect consumers,
including unchanged callers. Search within authorized sources for missing
dependencies. State the search boundary and unresolved uses. Identify shifts
of effort or risk between roles and phases. For code qualify
decisive relationships under [Modules](../../../rules/code/modules.md).
Distinguish observed consequences from predictions, exclusions and gaps.
Label preliminary consequences by proposal. Revalidate them against the
actual change before claiming final impact. For UI distinguish a local
application or exception from a material shared change. Leave design open.

For a shared proposal state its scope and reason. Report separately what
may be explored, what remains to verify, whether adoption of the exact
revision is approved and whether recording it is authorized. Leave
ungranted decisions open.
