# UI state transition maps

Give each UI state and transition a stable ID. For a state, record the conditions,
visible data and frame. For each transition, record the action or event, its
availability conditions, visible feedback, next state and effects on other UI
regions. Specify preserved or reset selection, filters and position. Show
material before/after pairs on the same data. Include accessible names, roles,
states and supported inputs. Where focus changes, state its location before,
during and after the transition, including failure and unavailable-action
outcomes. Review these decisions with the maps at Lo-fi and Hi-fi.

Maps and frames support visual scenario review. Transfer accepted behavioral
guarantees to the canonical Scenario owner at handoff. Classify accessibility
and focus as part of the implemented interaction contract.

For a flow with partly independent work, show when a consumer action becomes
ready from its actual input. If A supplies that input, the action can become
available while unrelated B loads. Show a failed A and the case where B is
also needed. Preserve limits and any existing shared completion conditions.

When URL and history carry UI state, exercise a supported deep link in a
new tab, reload and Back/Forward. Verify the promised filters and state and
the outcome for an inaccessible target.

When the UI promises undo, verify the restored persisted state by reading
it again, including the owner of any affected external effect. Show expiry,
confirmed failure or unconfirmed compensation with its own status and
available action. Show successful restoration when the source confirms it.

For an editable draft, trace a clean and changed form through a supported
attempt to leave, cancellation, departure and return. Observe values, save
status and focus. Include Back and reload where supported.
