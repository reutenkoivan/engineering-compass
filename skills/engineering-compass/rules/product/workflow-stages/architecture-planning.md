# Architecture planning

**Requires** the reviewed and approved business basis.

**Produces** a complete recommended plan whose scenarios, contracts, transition and proof are ready for architecture review.

**Invariant:** prepare a complete first architecture plan autonomously from the
reviewed and approved business basis. Recommend and detail a viable direction
before asking the operator to choose an architectural approach. Reuse exact
approvals and describe current → target → transition.

## Select rules for current plan decisions

Load the detail that can change a boundary, mechanism, guarantee, transition,
or proof decision in this plan. Record later actions with their owners and
prerequisites so they can select their own rules when they become active.

- For Code, resolve affected ownership, interfaces, state and effect semantics
  now. Select naming, dependency and performance details for the commitments
  this plan actually makes in those areas.
- Trace current and proposed observable paths for the design. Open Behavior
  model procedures when this action needs to define or reconcile a canonical
  Scenario or Check. When model updates belong to the transition, identify the
  affected paths and the later reconciliation action in the plan.
- For planned proof, define the guarantee, decisive observation and needed
  boundary or environment. Select deeper Testing rules when the current proof
  decision depends on their detail. Leave authoring Tests, Cases and fixtures,
  and reconciling actual evidence to their scheduled actions.

## Prepare the plan

1. Trace affected scenarios from a user action, API call, or external event to
   an observable outcome, including relevant failure paths. Establish accepted
   guarantees, current behavior, and available evidence. When these diverge,
   resolve which guarantee governs and whether a correction is in scope.
2. Survey repository packages. Within the affected branches and their consumers,
   examine modules and files to the depth needed for the decisions. Identify
   each material entity's responsibility, reason to exist, interactions, and
   consumers. Expand the analysis when a dependency or consumer reveals another
   affected responsibility. Build the current contract tree by semantic
   containment. Locate each contract at its owner and identify its guarantees
   and consumers. Record missing or disputed ownership and duplicated
   implementations where observed. Describe dependencies, calls, data flow,
   and execution prerequisites separately from the containment tree.
3. Trace the differences between current and target scenarios. Identify affected
   owners, contracts, consumers, and proof. Evaluate how well the current
   architecture supports the scenarios and localizes decisions expected to
   change. Estimate effort from changes, coordination, transition, and
   verification. When change spans several independent responsibilities or its
   class repeatedly crosses boundaries, compare a local solution with broader
   restructuring. For a systemic cause, consider changing the whole
   architecture. Compare viable options against the same scenarios, including
   immediate effort, transition risks, preserved guarantees, and effort for a
   subsequent change of that class.
4. Detail the recommended option. Show changed branches of the target contract
   tree, with one accountable owner for each target contract. Identify
   mechanisms, state/resources, and lifecycle. Define exact affected supported
   interfaces and guarantees for the review of access, compatibility,
   transition, and evidence. Start placement at the nearest existing owner.
   For concrete future iterations, show which business policy can change
   within its owner's boundary and which mechanisms and guarantees remain
   stable under the chosen approach. Justify new modules or packages by their
   independent responsibilities.
5. Plan transitions for affected consumers and data. Specify implementation,
   migration, and verification prerequisites and conditional branches. For
   each material new, changed, or preserved guarantee, identify its owner,
   mechanism, and sufficient planned evidence. Include assessments of affected
   file interfaces and use their results when classifying supported contracts.

**Invariant:** before review, resolve facts that could change the viability or
recommendation of the approach. Follow the applicable investigation or experiment
rules. Keep the plan in Architecture planning while an unverified assumption
about ownership, interfaces, or meeting an accepted guarantee can change the
recommended design. A missing business decision returns to the affected
business stage. A deferred verification has an owner, a method, and actions
for its material outcomes. The first version is ready when a reviewer can
follow each material guarantee from its scenario through the current and
target owners, mechanism, transition, and proof, and trace the rationale and
consequences of the recommended approach. Leave private implementation
details to implementation when the plan already constrains the relevant
contracts and proof.
