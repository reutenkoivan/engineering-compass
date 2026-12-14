# Behaviour routes

## Use when

The requested result is an ordering of actions, sections, decisions or research steps by goal and priority. For an interaction this includes deciding the priority of an action or status during a single transition.

## Requires

Goals, entries, available steps and outcomes. For UI include known permissions and open conditions through state changes and waits. Use applicable constraints on order and eligibility, including [document structure](../../../rules/documentation/document-structure.md) where relevant.

## Produces

Primary and secondary paths with priorities, changes of priority, branch conditions and points of return. Include the sources, decisions and revisions actually used, limits and open inputs.

## Procedure

Construct the main sequence per goal and entry from feasible steps.
Identify detours, choices, return points and where recovery takes priority.
For documentation place prerequisites where needed. For investigation
locate branches that resolve contradictions. For UI prioritize the permitted
action or status serving the role's goal in each relevant state and transition.
When no safe action exists, prioritize status and identify the limit. Leave
a step's priority open if eligibility is unknown. Missing presentation
alone leaves established priorities intact. Cite known signals, conditions
and results by source and revision. Record gaps without designing signals
or changing contracts.
