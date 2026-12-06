# Failures and effects

**Contextual choice:** invalid program configuration/static composition/lifecycle throws
synchronously; expected negatives after operation start are semantic results;
untrusted invalid data is validation failure; programming defects/broken invariants,
including invalid promised output, remain exceptions for the terminal/global boundary.
**Default:** use owner-specific results with needed guards, without wrappers for
unambiguous returns. Keep generic machinery/tags/dependency types/combinators private;
needed semantic construction may be public. No universal `Result<T, E>` is prescribed.
**Contextual choice:** `undefined` means omitted optional input/property; `null` one
narrow absence; reasons affecting recovery/observability/protocol mapping need semantic
outcomes. Invalid present data is failure; map external meanings explicitly.
Select the [Integration boundary](../integrations.md) when provider format,
translation or failure facts are needed to establish the result.

**Invariant:** infrastructure recognizes SDK/platform facts; the narrow semantic
owner assigns operation meaning; HTTP/CLI/UI adapters map it without reclassifying
exceptions. Raw causes/classes stay out of public results. Record causes once at
the infrastructure owner, not again above it; no diagnostics framework is implied.

**Default:** suspendable I/O, lazy loading, retry, acquisition/coordination uses
`Promise`; pure parsing/validation/classification/transformation/encoding stays sync.
**Invariant:** each operation has one mode across implementations: `T` or `Promise<T>`,
never `Awaitable<T>`, `MaybePromise<T>`, or `T | PromiseLike<T>`. Adding suspension
changes a sync public contract. Supported suspension normally makes all implementations
async; distinct lifecycles may warrant distinct operations. Cache hits/doubles retain
mode. Hypothetical suspension is insufficient; concrete planned use counts.

**Contextual choice:** accept `AbortSignal` only for owned cancellable waiting/retry/
queueing/acquisition/staging, not pure work. Distinguish caller cancellation, timeout,
invalidation and supersession. Commit is when the effect takes force, not necessarily
the last await. **Invariant:** observed precommit caller cancellation preserves old state and returns
cancellation; confirmed commit returns success despite later abort. Possible unconfirmed
commit needs owned unknown-outcome/reconciliation failure, not cancellation. A signal
neither proves no effect nor removes resource obligations.

For coherent state, stage/validate an inaccessible candidate before one observable
commit. Precommit failure/cancellation preserves active state; cleanup cannot weaken
this. One memory writer may swap a reference; concurrent external writers require
revision-checked transaction/CAS/conditional write against the candidate's base.
Select the Integration effect owner's rules for how a provider enforces that
condition and confirms the result.
Conflicts are semantic: permitted continuation rereads, prepares, validates and commits,
not resends stale content. Arbitrary effects do not thereby become rollbackable.

## External operation and cleanup

**Invariant:** when primary work and cleanup both fail in an external operation,
accidental exception precedence must not choose semantics. Retain caller-actionable
and recovery facts and defect channels while keeping raw causes private.
Include external resource ownership, cleanup, and completion in the
classification when those obligations are affected.
