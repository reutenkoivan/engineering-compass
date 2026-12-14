# UI transitions

## Use when

An interaction needs a timing decision for immediate feedback and any delayed outcome.

## Requires

An identified transition or equivalent specification with event, guard, outcome and dependencies. Use known readiness, latency, background, recovery and cancellation capabilities and [response criteria](../../../rules/ui/state-transition-maps.md#choose-the-response).

## Produces

A decision per supplied transition linked to source revision and ID, with
timing, reason, presentation states, actions, completion and recovery.
For unsafe actions specify both the UI restriction and which operation
owner rejects a direct attempt under the same condition. Flag missing
enforcement as a system gap.
For a missing recovery path report the consequence for capability readiness
separately from the user-visible status. Identify what remains unverified.
Include the sources, decisions and revisions actually used, limits and open inputs.

## Procedure

Separate what must happen synchronously from what may take time.
Apply the response criteria independently to each part and affected region.
Describe what is immediately available and what stays pending, including
how success, failure, loss of confirmation and re-entry affect the user.
Give introduced presentation states and transitions stable IDs, including
changes without a system transition. Check permitted recovery against the
owner’s [effect](../../../rules/integrations/effects.md) and [retry](../../../rules/integrations/retries.md)
guarantees. Return any required system change as a gap. Preserve the source
model and distinguish specified feedback from verified behavior.
