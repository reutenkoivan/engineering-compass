# UI

Keep the meaning of the interface with its semantic owner. Composition
coordinates the view and its state. Platform mechanisms, styling, and
customization serve its interaction contract.

## Select complete owners

Read every applicable owner in full.

- Read [Design systems](ui/design-system.md) to establish or rethink a system,
  or when designing, implementing, or reviewing a UI change. It owns the
  initial and incremental workflows and routes to the catalog when classifying
  candidate patterns.
- Read [UI composition](ui/composition.md) when changing or evaluating Page or
  widget responsibility, controlled rendering, view state, or view interfaces,
  including when deriving them from a design-system pattern.
- Read [UI customization](ui/customization.md) when adding, changing, or removing
  UI, including when existing Slots are expected to stay as they are. It owns
  customization review, SlotSet, and styling contracts.
- Read [UI platform interaction](ui/platform-interaction.md) for semantic
  actions, live handles, availability, accessibility, or focus and other
  platform mechanisms, including live handles exposed by composition and
  interaction contracts derived from state transition maps.
- Read [UI verification](ui/verification.md) when an affected presentation or
  interaction guarantee needs proof, including when planning, changing, or
  evaluating evidence.
