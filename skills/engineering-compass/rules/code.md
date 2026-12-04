# Code rules

Keep responsibility legible through interfaces and structure. Establish boundary
guarantees at their owners and account for the effects an operation starts.

## Select complete owners

Classify affected responsibilities and causal consequences; several rows may apply.
Read every applicable owner in full. Known unchanged facts can rule a row out;
unknown applicability requires facts from its narrow owner before dependent work.
These rows refine Code. Reclassify newly affected responsibilities and
apply local requirements.

| Owner | Load for | Alone insufficient |
| --- | --- | --- |
| [Modules](code/modules.md) | Responsibility/interface/decomposition (including the extraction rule when working on code comments), changes to file exports or exported entities, implementation form, file ownership, dependency direction, or composition. | Pure wording outside code comments with established unchanged responsibility and interface and no change to an exported entity. |
| [Frontend structure](code/frontend-structure.md) | File structure or layout in frontend implementation, or placement, discovery and delegation of a framework entry. | A UI consumer of headless code or a presentation change with known unchanged file structure and entry contract. |
| [State and values](code/state-values.md) | State/resource ownership, inputs/outputs, validation, normalization, value/type/guard guarantees or schema exposure. | Reading an unchanged value as a factual input. |
| [Failures and effects](code/failures-effects.md) | Outcome/absence channels, suspension, cancellation, retry/diagnostics, ordering/grouping, effect confirmation, commit or atomic publication, or simultaneous primary and cleanup failure in an external operation. | Merely running an unchanged command or mentioning an external effect. |
| [Code naming](code/naming.md) | Choosing or changing semantic names in code, including interface qualifiers, code filenames, and authored protocol or persistence names. | A descriptive label in a draft plan with names left open, or a spelling correction with unchanged meaning. |
| [Dependencies and performance](code/dependencies-performance.md) | A current decision about dependency choice, role, exposure or approval, an algorithm or cost, cache invalidation, or a performance claim. | An unchanged approved dependency or an architecture plan that states managed-provider capabilities, an asynchronous boundary, or recovery from an uncertain external write. Defer this child while dependency and performance decisions remain open. |

Establish scope from responsibilities and effects. Reclassify when an
investigation or change reveals another responsibility.

## Completion

Verify semantic boundaries and owned guarantees. Types/tests alone do not establish
responsibility, names, decomposition or evidence necessity. Reclassify new facts and
finish causal consumers, docs, checks and superseded-form removal.
