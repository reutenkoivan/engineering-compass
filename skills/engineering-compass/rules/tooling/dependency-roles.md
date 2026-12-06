# Direct dependency roles

**Invariant:** the narrowest actual consumer declares direct dependencies in roles
matching development/build/delivered use. Hoisting/transitive availability is insufficient.
Account for bundling/externalization, runtime, declarations and support promises; imports
alone do not decide roles. Frameworks are not automatically peers; optional requires a
real absence contract. **Default:** reuse version/catalog owners; manifests retain need/
role. Catalog membership neither declares consumption nor requires installation everywhere.

**Invariant:** approved changes align version source, manifests and lockfile through native
resolution. Inspect material transitive effects; do not hand-edit generated selection or
blindly remove lockfiles. Proven-unused removal includes causal imports, configuration and metadata.
Inspect affected manifests, lockfile/native graph, tool entries, plugin discovery,
supported environments and actual consumers; unknown use is not non-use. Retain applicable dependency approvals.
Effective graph changes separately need graph approval;
a version update need not change an edge. Prefer native static checks with sufficient
install/build/consumer evidence and resolution review.
