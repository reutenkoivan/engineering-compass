# Code rules

Keep responsibility legible through interfaces and structure. Establish boundary
guarantees at their owners and account for the effects an operation starts.

**Invariant:** a comment alone cannot justify extracting a function.

## Select complete owners

Classify affected responsibilities and causal consequences; several rows may apply.
Read every applicable owner in full. Known unchanged facts can rule a row out;
unknown applicability requires facts from its narrow owner before dependent work.
These rows refine Code. Reclassify newly affected responsibilities and
apply local requirements.

| Owner | Load for | Alone insufficient |
| --- | --- | --- |
| [Modules](code/modules.md) | Choosing, changing or evaluating implementation or how consumers reach it, including private code. Also covers module relationships or impact, responsibility/interface/decomposition, changes to file exports or exported entities, implementation form, file ownership, dependency direction, or composition. | Pure wording, including comment-only edits with no proposed extraction and known unchanged responsibility, interface and exported entity. |
| [Frontend structure](code/frontend-structure.md) | File structure or layout in frontend implementation, or placement, discovery and delegation of a framework entry. | A UI consumer of headless code or a presentation change with known unchanged file structure and entry contract. |
| [State and values](code/state-values.md) | State/resource ownership, inputs/outputs, validation, normalization, value/type/guard guarantees or schema exposure. | Reading an unchanged value as a factual input. |
| [Failures and effects](code/failures-effects.md) | Outcome and absence channels, suspension, cancellation, effect confirmation, commit, atomic publication, or a simultaneous external primary and cleanup failure. | An unchanged invocation or a retry/diagnostic-only edit with established unchanged failure and effect semantics. |
| [Retries](code/retries.md) | Operation retry ownership, eligibility, budget, identity, reconciliation, or events required by retry policy. | An established unchanged retry contract used as a fact. |
| [Diagnostics](code/diagnostics.md) | Typed observations, passive reporter and fallback boundaries, or changing event fields, their normalized reason, or other diagnostic content, even with unchanged transport. | Unchanged diagnostic observations supplied as facts. |
| [Groups and ordering](code/groups-ordering.md) | Independent or dependent groups, ordering, concurrency, correlated results, or atomic/reporting group contracts. | Unrelated use of asynchronous operations. |
| [Code naming](code/naming.md) | Choosing or changing semantic names in code, including interface qualifiers, code filenames, and authored protocol or persistence names. | A descriptive label in a draft plan with names left open, or a spelling correction with unchanged meaning. |
| [Dependency decisions](code/dependencies.md) | Dependency choice, role, exposure or approval. | An unchanged accepted provider or a dependency decision deferred to later work. |
| [Performance](code/performance.md) | Algorithms, passes, working set, invalidation or a performance claim. | Unchanged algorithm and cost used as facts. |

Establish scope from responsibilities and effects. Reclassify when an
investigation or change reveals another responsibility.

## Completion

Verify semantic boundaries and owned guarantees. Types/tests alone do not establish
responsibility, names, decomposition or evidence necessity. Reclassify new facts and
finish causal consumers, docs, checks and superseded-form removal.
