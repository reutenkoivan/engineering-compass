# Cache validity

**Invariant:** cached reuse preserves current guarantees for meaningful inputs and
environment. Old success cannot replace required fresh external effects/current-state
checks. Account for scope/arguments, configuration, dependencies/toolchain/environment
and outputs through verified native mechanisms, not mandatory custom hashes/all-env
lists. Restore consumer-needed outputs, not just logs. Mutable external state needs
sufficient identity/correspondence or fresh execution. Persistent watch/dev startup and publication
are not replayed completion. Preserve applicable noncacheable contracts for persistent,
secret and nondeterministic external checks. Cache changes need valid reuse, relevant
invalidation and restored-output proof; a hit is not a new run and mandates no permanent
double execution.
