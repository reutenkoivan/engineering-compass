# UI platform interaction

## Platform actions and accessible interaction

**Contextual choice:** a genuinely needed live platform handle can be a separate
explicit context with purpose and use boundary, apart from stable semantic input.
**Default:** use it synchronously; asynchronous use needs a concrete validity and
lifetime contract. Renaming a store/router/i18n client to `context` does not make
it a narrow platform handle.

**Invariant:** the semantic interaction owner decides the result; the platform-facing
owner executes its mechanism. A widget/internal module can own it; Page is not a
mandatory coordinator. **Default:** use existing framework/platform capabilities
for focus, scrolling, measurement, and effects; managers/wrappers need independent
responsibility. For a needed narrow platform capability define use moment, target
validity/lifetime, unavailable-target outcome, and cleanup owner. Apply the same
synchronous Default to a narrow platform capability. Created listeners/observers/effects
are cleaned up by their owner; borrowing a handle does not transfer disposal.
Measurements enter templates explicitly. No universal timer, ref, manager, focus
trap, or return-focus algorithm is prescribed.

Visible state, accessibility semantics, and actual interaction express one contract.
Define purpose, state, actions, supported inputs, and their platform accessibility
meaning. Roles, names, state attributes, keyboard and focus behavior follow that
contract. Unavailable actions cannot initiate through supported UI input methods;
disabled appearance alone is insufficient. Inertness does not impose a universal
focusability policy: focus, explanation, and other interactions remain contractual.
Availability arrives through the prepared interface; domain preconditions remain
enforced by the operation owner and are not safeguarded only by a button.
**Default:** use suitable native/chosen-library semantics. A custom mechanism needs
a concrete need and complete interaction contract. Preserve these guarantees through
Slot, styling, and composition changes; no universal ARIA/tag/scanner/WCAG-version
policy is introduced here.

When a control moves under a stationary pointer, observe hover and activate
near its boundary in the real platform. Verify that the promised target stays
available and receives the action. Check focus and activation independently
when motion affects the keyboard path. Cover the supported reduced-motion mode.

When drag moves or reorders an item and the gesture is incidental to the
task, provide and exercise an equivalent single-pointer path without dragging.
For example, a Move action can offer a destination choice. Check the keyboard
path separately. Verify an allowed move and the result for a disallowed
destination under the same operation contract.

When composing platform props, preserve the owning component's required
semantics and protection. A menu trigger in a form keeps its non-submit type.
Where handlers compose, check which run, their order and effect, including
the outcome of an allowed cancellation.

When several supported inputs supply one value, normalize them through the
same contract. For a verification code, compare the validator's exact value
after typing, pasting the complete code and supported autofill. Verify
incomplete and expired cases separately.
