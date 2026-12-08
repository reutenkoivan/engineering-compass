# Retry semantics

**Invariant:** the effect owner owns retry, including SDK/outer mechanisms; no nested
retry of one effect. Preserve intent, identity, input, payload, precondition and
idempotency key. Prove idempotence/deduplication/conditional protection; failure/timeout
alone is insufficient. Unknown commit needs reconciliation or duplicate protection.
Replanning confirmed conflicts differs from request repetition; safe repetition does
not make every failure retryable. When investigation exposes an external
effect behind an apparently local retry, establish how the external contract
confirms or reconciles that effect before changing retry behavior. Select
[Integration rules](../integrations.md) for provider retry, confirmation or
conditional continuation.
**Default:** composition supplies `false` or both `maxAttempts` and `maxElapsedTime`.
Include the first attempt and elapsed work/delays; the first bound or cancellation
stops repetition. `false` preserves the initial attempt. Classification, backoff,
identity, reconciliation and state stay with the owner, not injected algorithms.
Immutable budgets may be shared; equal limits do not justify an executor. Exhaustion
proves neither no effect nor rollback; active-attempt interruption stays contractual.
No universal bounds/backoff apply.

Select [Diagnostics](diagnostics.md) when event content or its diagnostic
contract changes.

**Invariant:** planned retries emit nonterminal `retry-scheduled` with safe normalized reason,
attempt, elapsed time and delay. Budget end stops repetition. A confirmed final
failure emits one terminal logical-operation failure. An unknown effect remains
open for reconciliation of the same attempt, with neither a confirmed failure
event nor an increment in the confirmed failure count. Record a later confirmed
effect once and retain the earlier uncertainty in the attempt history. No raw
causes in payloads.

## Receiving interface

Apply retry identity and effect proof at any API boundary, including module or
package APIs. For a retryable effect, the receiving owner must establish the
promised duplicate protection under concurrency and throughout the supported
redelivery window. With keyed deduplication, reserve the key and input identity
atomically with respect to competing requests. Reject conflicting input for the
same active key and define what a duplicate sees while the first is in flight.
Replay the original result when the contract promises it. Align key and result
retention with the redelivery window and define what expiration means.

For example, through a package's exported API exercise an in-flight duplicate,
an identical repeat after completion, a conflicting value and the window boundary.
Check the effect at its owner. A timeout after a possible write stays unknown
after budget end until that same attempt is reconciled. Verify no new submission
and no confirmed failure during uncertainty, then one accounted result when the
effect is known. Check the confirmed failure case separately.
