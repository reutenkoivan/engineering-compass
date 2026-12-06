# Performance

**Default:** one pass per semantic stage with linear-or-better time and auxiliary-memory posture. A
stage needs a result/invariant/reuse boundary; extracting a function does not make a
mechanical repeat semantic. **Invariant:** discuss non-single-pass choices beforehand
with input dimensions/bounds, passes, retained output, auxiliary memory and simpler
alternative; justified sorting/indexes are allowed. **Contextual choice:** full/partial
computation follows bounds, changed set, frequency, reuse, invalidation and working set.
**Default:** intermediate collections need a semantic boundary; no cosmetic copies.
**Invariant:** invalidation has an owner; partial recomputation is not inherently faster.
Numerical claims record platform/environment, data shape/volume, warm-up, repetitions,
statistic, evidence owner and threshold status. Only accepted thresholds support passed
budgets; otherwise measurements are diagnostic. Big-O is not latency. Use reproducible
owned evidence without mandatory benchmarks per edit or a prescribed runner.
