# External retries

Classify retry ownership, retryable failures, request identity, safety,
budgets, and cancellation. Account
for caller, adapter, SDK, and every physical attempt. Use a sufficient SDK
facility or remove duplicated loops. Do not wait a delay that cannot fit.
A budget does not physically interrupt noncancellable in-flight work.

**Invariant:** idempotency must cover the actual provider scope, lifetime, and
conditions. A field named “key” is insufficient. A conditional write can prevent
duplicates without revealing whether our prior attempt or another writer caused
a conflict. Timeout or disconnection does not prove absence. When an attempted
external effect has an unknown outcome, establish provider confirmation and
reconciliation before deciding on retry. Determine whether changes affect
supported outcomes, the Scenario or its Checks, or the evidence that proves
them. No universal key generation, units, headers, or library are prescribed.
