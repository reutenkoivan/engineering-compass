# UI

Keep the meaning of the interface with its semantic owner. Composition
coordinates the view and its state. Platform mechanisms, styling, and
customization serve its interaction contract.

**Default:** make the relevant status or permitted action discoverable from
the user's entry in each affected state and transition. Give status priority
when action would mislead. Preserve context, informed consent, refusal and
accessible alternatives. Check discoverability without supplying the route.

## Customization review

**Invariant:** adding, changing, removing, or reviewing UI requires reviewing existing and new customization
within the affected responsibility and its consequences. Decide whether to retain,
introduce, change, or remove a Slot. A confirmed sufficient design may stay unchanged.
**Default:** start with defined child composition. Customization needs a concrete
accepted use, including planned use; there is no minimum actual-consumer count.

Under this invariant, identify affected responsibilities, variability and actual
or planned uses; decide what to retain, add, change or remove. For each changed
contract reconcile causal consumers and verify preserved or revised guarantees.

## Select complete owners

Read every applicable owner in full.

- Read [Design systems](ui/design-system.md) to establish or rethink a system,
  to design, implement or review a UI change, or when another task uses,
  evaluates or changes a shared visual decision. It routes to the catalog
  for candidate pattern classification.
- Read [UI state transition maps](ui/state-transition-maps.md) when creating,
  changing, or reviewing a map, when the active visual stage requires one,
  or for a single UI transition, timing, pending action or recovery decision.
- Read [UI composition](ui/composition.md) when changing or evaluating Page or
  widget responsibility, controlled rendering, view state, or view interfaces,
  including when deriving them from a design-system pattern.
- Read [Slot composition and SlotSet](ui/customization.md) when evaluating
  an existing or proposed replacement point or when its causal contract changes.
- Read [Styling contracts](ui/styling-contracts.md) when evaluating or changing
  a supported styling surface or an affected consumer.
- Read [UI platform interaction](ui/platform-interaction.md) for semantic
  actions, live handles, availability, accessibility, or focus and other
  platform mechanisms, including live handles exposed by composition and
  interaction contracts derived from state transition maps.
- Read [UI verification](ui/verification.md) when an affected presentation or
  interaction guarantee needs proof, including when planning, changing, or
  evaluating evidence.
