# UI customization

## Customization and its maintenance

**Invariant:** adding, changing, or removing UI reviews existing and new customization
within the affected responsibility and its consequences. Decide whether to retain,
introduce, change, or remove a Slot. A confirmed sufficient design may stay unchanged.
**Default:** start with defined child composition. Customization needs a concrete
accepted use, including planned use; there is no minimum actual-consumer count.

Prefer Slot composition for alternative child implementations sharing one semantic
role contract. Configuration configures one cohesive implementation. Do not hide
different responsibilities, structures, interactions, invariants, or lifecycles
inside parameter-switched implementations. Flag count or naming does not replace
that analysis. Values/availability use ordinary inputs/actions, appearance uses
a styling contract, and replacement of immediate public children uses a flat
SlotSet. Universal private variability or test-only substitution is not sufficient
reason for a public customization contract.

Replacements honor their role's inputs, actions, guarantees, and state/resource
ownership. They do not duplicate domain rules or introduce hidden application
state into a controlled template. Review follows this sequence: identify the
responsibility, variability, actual/planned consumers → choose retain/add/change/
remove → justify narrowed capabilities → migrate composition, implementations,
interfaces, entries, consumers, docs, and evidence → verify state/actions/lifecycle
and remove obsolete support.

Remove a Slot only when its capability is obsolete or completely satisfied by
the intended contract. One implementation or zero current users is insufficient
if an accepted plan still needs replacement. Unknown external usage is not absent
usage. Removing a replacement point need not merge an independent child into its
parent. Moving alternatives behind configuration flags is not simplification.
Migrate to the target without compatibility-only parallel forms; fewer Slots or
successful rendering alone does not prove the transition complete.

### SlotSet and styling contracts

**Invariant:** a SlotSet is a flat set of one owner's immediate public child
presentations, named by semantic role. Each takes its narrow child interface,
not parent props/resources. Expose explicit semantic leaves, not a barrel of the
private tree. Deeper customization belongs to that deeper owner's contract, not
parent path maps. Private app slots do not each require a package subpath.

Preserve selected implementation identity under the framework during ordinary
data updates. Runtime replacement is an explicit composition change with defined
state/lifecycle effects. Slot identity and props-snapshot stability are different;
no forever SlotSet-object identity, global cache, or mandatory memoization follows.
Define supported replacements, each default's owner, whether partial sets are
allowed, and supported absence meaning. Do not assume universal `Partial<SlotSet>`,
deep merge, resolver, or `undefined`/`null` semantics. Migrate overrides/defaults,
interfaces, entries, and consumers together. Matching names/props do not establish
behavioral interchangeability. Verify data updates versus actual replacement and
their relevant lifecycle/import consequences.

The owner defines its supported styling surface, preserving behavior/actions.
Avoid arbitrary DOM/platform passthrough and dependence on private markup.
**Default:** narrow appearance values configure one cohesive implementation;
density/variant options undergo the same responsibility analysis. Concrete caller
needs can justify tokens, CSS variables, class hooks, or other points with explicit
target, scope, defaults, and precedence. Neither `className` nor `style` is universally
forbidden. Styling does not authorize replacing semantic actions with event props
or removing Slots by hiding implementations behind conditionals. Ordinary state/
availability conditions alone need not be a Slot. Remove obsolete styling surfaces
with their causal uses. No CSS system or visual-test infrastructure is mandated.
