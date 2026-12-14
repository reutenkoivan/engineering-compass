# UI state transition maps

## Choose the response

Apply to an individual transition as well as a complete map. Decide separately
when input is acknowledged, when the effect is known and when related actions
become available. Ground timing in measurements or explicit uncertainty.

| Condition | Visible treatment |
| --- | --- |
| Local outcome is known within the interaction without waiting | Respond synchronously. Show local validation, selection or acknowledgement immediately. |
| The next action needs an unresolved result | Show loading or progress on the dependent region. Keep unrelated work available. |
| The operation owner accepts durable work that survives leaving | Show a deferred queue with identity, status and a return path. Distinguish submission, acceptance and completion. |
| Existing data remains usable during refresh | Update in the background and indicate freshness and failures. |
| A predicted result is safely reversible and conflicts can be reconciled | Mark the optimistic value pending. Confirm or correct it without overwriting newer work. |

Combine techniques by phase or justify another response by the same
constraints. Keep actual effect status with its owner. Specify timeout,
unknown outcome, late or duplicate responses, focus and announcement,
cancellation and safe retry where applicable. Leaving a view alone proves
no cancellation. During waits and unknown outcomes keep unsafe actions
unavailable, including repeats and actions that require confirmed success.
Cover all supported inputs and shortcuts. Keep independent work usable.
Verify that each operation owner rejects bypasses. Surface permitted
reconciliation of the original attempt.
If unavailable, show uncertainty and the recovery gap. Reconciliation
remains unmet. A single decision need not produce a map.

## Full UI map

Require a consolidated map when requested, when the project or active
visual stage requires it, or when the agreed handoff needs a combined
view of states and transitions across frames. A standalone decision about
one response or delay alone does not require a full map.

Give each UI state and transition a stable ID. For a state, record the conditions,
visible data and frame. For each transition, record the action or event, its
availability conditions, visible feedback, next state and effects on other UI
regions. Specify preserved or reset selection, filters and position. Show
material before/after pairs on the same data. Include accessible names, roles,
states and supported inputs. Where focus changes, state its location before,
during and after the transition, including failure and unavailable-action
outcomes. Review these decisions with the maps at Lo-fi and Hi-fi.

Maps and frames support visual scenario review. Trace presentation-only
states and behavioral guarantees separately, including exact model and
frame revisions, missing links and relevant observations. Link accepted
behavior to its canonical records at handoff. Classify accessibility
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
