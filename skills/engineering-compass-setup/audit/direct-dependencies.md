# Audit direct dependencies

During a full Setup audit, audit **every direct external runtime/development/peer/
optional dependency across all accepted install units**, including contractual environments
and concrete planned use. Establish each problem, consumer, actual/approved use, role,
version source and significant install/build/runtime/delivery effects. Use manifests,
lockfile, native graphs and analyzers; include tool entries, plugin discovery, environments
and public contracts before declaring unused. Missing textual imports prove no absence.

For each dependency, recommend justified `accept`, `replace` or `remove`; keep unresolved use/unverified
alternatives unknown. Transitives are footprint: name significant problematic nodes,
without a separate whole-lockfile approval list. **Default:** one coherent review records
reasons/decisions/unknowns and reuses exact approval. Auditing does not perform replacements.
Ordinary changes audit affected dependencies. No permanent registry or
new scanner is mandated.
