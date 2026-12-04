# Integrations

Own the consumer's requirements at its boundary and the provider mechanics
at their adapter. Define external guarantees in terms of outcomes the owning
contract can establish, including responsibility for uncertainty.

Read every applicable owner in full. Classify affected code contracts and
shared operation semantics as the boundary reveals them.

For an architecture plan, select detail for the integration guarantees the
current design must settle. Record remaining provider decisions and their proof
as prerequisites. For example, uncertainty after a write selects Effects, and
conditional replay selects Retries. Select provider representation, failure
mapping, or diagnostic delivery rules when that decision is part of the plan.

| Owner | Read when the task affects |
| --- | --- |
| [Boundaries](integrations/boundaries.md) | Capability ownership, adapter seams, provider wiring, or composition. Include Resources when the boundary acquires, receives, or transfers a resource. |
| [Representations](integrations/representations.md) | Incoming or outgoing data, translation, validation, or wire guarantees. |
| [Failures](integrations/failures.md) | Provider failure classification, semantic outcomes, diagnostic causes, or distinguishing defects from expected failures. |
| [Resources](integrations/resources.md) | Resource acquisition, borrowing, transfer, lifetime, or cleanup. |
| [Effects](integrations/effects.md) | External confirmation, cancellation, uncertain outcomes, writes, or commit semantics. |
| [Retries](integrations/retries.md) | Repeating an external operation or evaluating retry safety and budgets. Include Effects when an attempted external effect has an unknown outcome. |
| [Batch processing](integrations/batch-processing.md) | External groups, concurrency limits, prerequisite order, or correlated outcomes. |
| [Diagnostics](integrations/diagnostics.md) | Diagnostic delivery, receipts, or retry events. |
| [Verification](integrations/verification.md) | An affected integration guarantee needs proof, including when planning, changing, evaluating, or reporting evidence. |
