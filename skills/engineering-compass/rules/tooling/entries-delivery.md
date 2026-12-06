# Entries and delivery artifacts

**Invariant:** one authored public-entry map owns the supported surface; outputs,
exports and declarations agree. Private directories are not entries. **Default:** build
configuration owns the map and native tooling derives outputs/metadata; another accepted
native owner is valid with singular authorship. Shared mechanics do not own package
entries. Do not independently edit generated exports. For accepted built-package
contracts, consumers use supported specifiers; source aliases prove no boundary.
This is not a blanket alias ban.

**Invariant:** every derived artifact has authored source, generator, inputs and consumers.
Change source/regenerate; remove stale/unapproved outputs within owner scope. Generated
does not imply uncommitted, excluded from typecheck or unpackaged. Preserve agreed subpaths
during internal remapping. Use static import/entry enforcement and build evidence;
`.d.ts` presence proves not every type guarantee. For special authored checks use
[declaration evidence](../testing/declarations-artifacts.md).

**Invariant:** delivery contracts define consumer entries, runtime files, resources,
metadata and needed docs. Native packing realizes selection; checkout/build presence
proves no inclusion. Private intent cannot replace export/packing restrictions. **Default:**
native static artifact/package analyzers and inventories prove their properties; runtime
import/CLI/consumer execution proves its distinct guarantee. Each extra resource/check
targets our packaging/composition defect, not bundler internals. Verify promised formats,
conditions and environments only; ESM-only needs no CJS.

Development uses proportional checks, not perpetual packing. Delivery verifies the final
candidate after transformations and delivers **that candidate**; later changes need
corresponding evidence. Record candidate, scope, environment, results and gaps with
sufficient existing facilities. Retain the identity of the exact packed or installed candidate and use
its supported entries for consumer checks. Inspect required files and type
links separately from evaluating specialized compile/declaration cases. Artifact validity infers neither SemVer nor publication authority.
