# Operations

Use these rules for proof supporting a risky release's recovery or containment
plan, operational alert delivery, or aggregate metrics used in operation.

- Read [Recovery](operations/recovery.md) when a release decision relies on
  restoration or a fallback that bounds the impact.
- Read [Observability](operations/observability.md) for actionable alert delivery
  or the dimensions and cost of aggregate operational metrics.

Release policy owns the release decision. Integration rules own the contract
of external effects and compensation. Diagnostics owns the content and
transport of individual events. Testing owns the sufficiency of the proof
method. Apply those owners when their conditions hold.
