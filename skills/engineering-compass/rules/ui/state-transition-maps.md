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
