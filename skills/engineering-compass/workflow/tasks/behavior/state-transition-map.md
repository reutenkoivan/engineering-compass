# State transition map

## Use when

A finite-state model or internal consistency check is needed for code, a process, documentation, testing or interaction.

## Requires

Model boundary, behavior and events from paths, requirements, an existing machine or code. For revision include the current model and changed facts. Apply applicable state and effect ownership constraints.

## Produces

A referenced table or diagram with stable state and transition IDs, entries, terminal states, intentional cycles, coverage and conflicts. Include the sources, decisions and revisions actually used, limits and open inputs.

## Procedure

Identify the subject and the descriptive or intended basis. Mark differences
between contract and observed implementation. Define finite states and an
initial state per entry. Keep IDs, dates and other guard parameters as data.
Record source state, event, guard, target, observable outcome and owned
effects. Include invalid event and failed guard handling. Check reachability,
meaningful branches and unambiguous selection for identical context.
Trace paths back to their conditions and events. Retain IDs while meaning
holds. Keep model IDs local to projections and preserve canonical identifiers
and ownership. Report missing behavior instead of silently defining it.
