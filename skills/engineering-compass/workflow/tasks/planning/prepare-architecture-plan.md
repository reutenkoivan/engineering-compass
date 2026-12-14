# Prepare an architecture plan

## Use when

A complete first design or a material revision of that design is requested.

## Requires

The current independently reviewed and operator-approved business basis.
For a revision use the full current plan and the change in direction,
facts or requirements. Include current behavior, affected responsibilities,
supported interfaces and available evidence. For formal shared UI work
require the relevant completed research, agreed reference scope and
classification under the [design criteria](../../../rules/ui/design-system.md#research-and-visual-review-criteria).

## Produces

A complete recommended plan with affected scenarios, contracts, transition
and sufficient planned proof. If a fact or decision that could change
viability or the recommendation is missing, identify it and its consequence.

Include source and rule revisions actually used, limits and outstanding inputs.

## Procedure

Prepare a viable first recommendation autonomously before asking the
operator to choose an architecture. Reuse exact approvals and describe
current → target → transition.

1. Trace affected scenarios from a user action, API call or external event
   to observable outcomes, including failure paths. Establish accepted
   guarantees, current behavior and evidence. Where they diverge, resolve
   the governing guarantee and whether correction is in scope.
2. Survey affected repository packages and their consumers to the depth
   needed for the decision. Identify each material entity's responsibility,
   interactions and consumers. Expand when a consumer or dependency reveals
   an affected responsibility. Build a contract tree by semantic containment
   with each contract's owner and guarantees. Identify missing or disputed
   ownership and duplicated implementations. Describe calls, dependencies,
   data flow and execution prerequisites separately from that tree.
3. Trace the difference between current and target scenarios through owners,
   consumers and proof. Assess how effectively existing architecture
   localizes the decisions expected to change. Compare viable options
   against the same scenarios, including effort, risks, preserved guarantees
   and the cost of a later change of that class. Include broader restructuring
   when the cause spans responsibilities or is systemic. Compare
   available proposals under the same approved criteria. Apply
   [module provenance](../../../rules/code/modules.md) to dependencies.
   Use established UI scope, impact and unresolved constraints when relevant.
4. Detail the recommended target tree with one owner per contract. Specify
   mechanisms, state and resources, lifecycle, exact affected supported
   interfaces, and guarantees for access, compatibility and transition.
   Start placement with the nearest existing owner. Justify new modules
   or packages by independent responsibilities. For likely concrete
   iterations show which policies can vary and which guarantees remain stable.
5. For affected consumers and data, specify implementation, migration and
   verification prerequisites and conditional branches. Assess affected
   file interfaces. For each material new, changed or preserved guarantee,
   show its scenario, owner, mechanism, transition and decisive planned
   observation. Where defining or reconciling a canonical Scenario or Check
   belongs to the transition, identify the action and affected paths.

Apply [proof criteria](../../../rules/testing/proof-environments.md) to the plan.
Resolve facts about ownership, interfaces or feasibility before presenting
a recommendation they could change. A deferred verification identifies the
owner, method and actions for material outcomes. Establish the evidence
boundary or environment when it affects the plan's proof. Leave Test,
Case and fixture authoring and private details to execution when the plan
already establishes relevant contracts and evidence. For a revision,
reconcile decisions and effects across the complete plan.
