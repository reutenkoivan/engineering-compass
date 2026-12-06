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
attempt, elapsed time and delay. Exhaustion emits one terminal logical-operation failure;
eventual success emits none solely for earlier attempts. No raw causes in payloads.
