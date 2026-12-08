# Groups and ordering

**Contextual choice:** interface-bounded fixed-small work uses `Promise.allSettled`
or explicit settlements; arbitrary input-driven work uses a bounded scheduler at
the constrained resource owner; dependent work follows prerequisites. A currently
short arbitrary list is not bounded by contract. Pure sync work need not become async.
**Invariant:** collect every independent settlement, correlate semantic failures to
input identity; one failure alone does not cancel siblings. Multiple unexpected
rejections remain defects via `AggregateError`, not public raw-cause entries.
Failed prerequisites stop continuation; distinguish observable `notAttempted`.
Direct fallible `Promise.all` neither gathers every result nor cancels siblings;
it cannot prove this obligation. No universal time/concurrency number applies.

**Contextual choice:** `atomic` stages and commits complete groups; `reporting`
finishes possible work with `succeeded`, `failed`, `notAttempted`. Exactly one
correlated final outcome per input; staging is not publication, unknown commit is
not absence, and notAttempted means never started. Parallelism/`allowPartial` does
not establish either contract; atomicity needs a real common commit. The owner
defines exact types and defect combinations. **Default:** buffered results preserve
input/contractual canonical order. Completion order requires a named streaming
contract and concrete consumer; execution and result order differ.

Let actual prerequisites and the governing contract determine when work can
start. If C consumes A while B is independent, C may start before B finishes
under the same resource and concurrency limits. C still waits when its scenario
also consumes B. Where timing informs the decision, compare the critical path
under equal limits. Preserve failure isolation and the result or publication
contract.
