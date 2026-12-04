# External resources

## Implementation: resources and effect truth

Include affected resource acquisition, ownership, borrowing, transfer, and
completion in the classification.
**Invariant:** receiving a capability alone does not transfer ownership.
**Contextual choice:** lifetime follows an operation, adapter session, or
application composition with appropriate access/state/completion guarantees.
Keep these lifetimes out of mutable global registries. Account for
composition and wiring when planning ownership of application resources. Await
promised async completion or explicitly transfer that obligation to another owner. A returned
stream/handle must remain usable under its transfer/borrowing contract. Failed
cleanup is not confirmed release; no universal cleanup API, timer, or retry is implied.

**Contextual choice:** classify cleanup by its guarantee. A required flush can be
part of the primary effect; release can remain an outstanding obligation; deferred
staging deletion is valid only if the contract permits it. **Invariant:** preserve
all established facts: unconfirmed effect is not success, confirmed effect is not
retrospectively absent, and confirmed effect does not prove every obligation
succeeded. Unknown effect retains a reconciliation owner. When both primary
work and cleanup can fail, classify the combined failure semantics and
caller-actionable outcomes. **Default:** use sufficient
existing operation/resource/diagnostic contracts; clarify unresolved
consequences before dependent implementation. No
universal cleanup-wins, cleanup-ignore, or two-errors-means-`AggregateError` rule
applies. Passive telemetry's no-throw rule does not automatically apply to `flush`,
`close`, or `release`. Verify meaningful combinations, not an obligatory cross-product.
