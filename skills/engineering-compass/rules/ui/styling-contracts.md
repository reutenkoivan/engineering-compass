# Supported styling contracts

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
