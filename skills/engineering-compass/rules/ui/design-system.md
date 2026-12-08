# Design systems

A design system defines the foundations, components, composition, behavior, and
interaction guarantees a product's UI shares. The canonical project profile owns shared visual decisions and accepted exceptions; the product, UI, and Scenario owners keep
their established responsibilities.

## Choose the scope

**Invariant:** for every UI design, implementation, or review task, find the
affected UI owner and the applicable system rules, components, and references
before deciding what to change. Identify the required outcome and what must be
preserved. If an established pattern covers the outcome, apply it to the local
composition. If its guarantee or boundary obstructs the outcome, propose the
smallest sufficient revision with rationale, owner, affected consumers, and
proof. Changing a product guarantee brings its semantic planning and
review into scope. A local exception needs a concrete scope and reason.

Find the effective project profile and exceptions for the affected scope.
A project can keep them in its existing entry or in a `design-system` virtual
package when the [virtual package rules](../documentation/virtual-packages.md)
apply. Consult Documentation for that lifecycle; refer to native owners for
implemented tokens, themes and wiring. An approved target profile and the
current profile can both apply to different claims or consumers.

When a shared profile is absent, derive a local working baseline from
consistent existing surfaces, active tokens and the component actually used
in the affected scope. Name the sources and scope. Report conflicting evidence
to the owner as an unresolved shared decision.

## Pattern classification

Read the [pattern catalog](pattern-catalog.yaml) when planning a new or materially
changed screen, layout/navigation, or interaction pattern, including before
Lo-fi. Start with the user goal, information, action, and constraints such as
volume, width, and available data. Apply the catalog's `selection_policy` to
candidate search, evidence, and the result. Record the applicable screen
archetype, layout/navigation pattern, and interaction/workflow pattern with
their IDs and relationship to UI responsibilities. The catalog owns matching
and identity rules. When deriving structure and contracts, classify the
affected UI composition and module boundaries.

## Research and visual review criteria

For approved research sources, establish User Persona, Journey Map and User
Flow with alternatives, frequency, data sources and failures or absence.
Identify the proposed usability advantage and its possible observation.
Classify references as visual, behavioral or combined and record the role,
scope and observation of each applicable property.

A Lo-fi comparison has two meaningfully different variants and one balanced
variant on the same typical and large fixtures for the same flows. Apply
agreed visual reference properties to structure and behavioral references to
actions and state. Show how users find and act beyond the first screen with
numbered frames and [state transition maps](state-transition-maps.md). Check
branches, guards, preserved/reset context, feedback, inputs and focus.
The realistic walkthrough covers a frequent action and, where relevant,
finding an item in a large set. Observe action, visible response and next step.

Hi-fi has two representative surfaces with different composition or density.
Use the established style or a neutral baseline for a new system. Show
agreed actions and feedback, applicable ordinary, loading, empty and error
states, and narrow, ordinary and wide available widths. Where relevant,
combine long localized content and large lists or trees at the narrow width.
Use agreed framing and measure the available UI area within it.

Give the Lo-fi alternatives comparable widths, user task, success and
error paths, typical and long data, and a distinguishing observation for
each proposed advantage. For the balanced design, follow a real composition
change and check that promised selection, draft and focus carry through.

For Hi-fi with localized text, use an actual supported script, font and width
that exercise its constraints. Check mixed-direction Arabic or Japanese line
breaks when applicable, including the visibility and availability of the
main action.

Review the affected primitive's variants and states side by side under
comparable conditions. For a focus treatment, exercise the actual keyboard
path in addition to comparing the visual indicator.

## Visual profile criteria

A complete profile captures visible character and references, color and
themes, typography, spacing and density, icons, shapes and surfaces,
illustration and backgrounds, and motion. Expand applicable categories to
actual roles, states and components. Record value, scope, priority and source,
including explicit values, confirmed inheritance or a delegated proposal.
Record why exclusions do not apply. A proposal gives two or three traits
grounded in purpose and operator preferences. For each relevant surface,
record its task and the visible criterion for each relevant agreed trait.

Compare candidates using the same representative frame, data and state.
For each show its visible principle, purpose and consequence. Validate shapes
and backgrounds with real content, contrast, control visibility and supported
widths. Show motion through static keyframes and timing, repeated and
reduced-motion states, and applicable controls and focus behavior. Web
decorative motion that starts automatically and continues over five seconds
alongside content provides pause, stop or hide. That control remains effective
as focus moves and other content is used.

A shared trait is confirmed when the operator independently names its
supporting common feature, and the feature is new or more apparent on both
surfaces than on their own baselines. Where a reference is relevant, show the
difference from it as well. Check hierarchy, readability, contrast,
affordances and state recognition across affected themes, widths and states.

Tie the prominent visual cue to the user's main task and next action.
Trace factual amounts and statuses to the responsible records, including a
control where styling is correct but a displayed amount is wrong. Mark
fictional data where the reader might take it for fact.

For motion tied to an opening control, check the actual anchor and origin,
including after the platform flips placement. Preserve content and actions
with reduced motion.

When visual labels use numbers, headings or indentation, check that they
communicate the actual sequence or grouping. Optional alternatives read as
independent. Headings stay with their groups at narrow widths.

## Shared decisions at handoff

Base each shared rule on a semantic role or guarantee with concrete current
or accepted future uses. Check existing rules, semantic tokens and variants.
Record owner, scope, applicability, observable guarantee and consumers.
Screen-specific details stay with the screen owner. The accepted profile,
frame references, maps, and decision links must remain accessible with the
project's canonical owners, including during incremental changes.
