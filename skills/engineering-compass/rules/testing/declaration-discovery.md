# Test placement and native discovery

**Default:** locate evidence beneath its semantic owner:

```text
test/scenarios/<scenario-id>/<behavior>.scenario.test.ts
test/scenarios/<scenario-id>/<behavior>.scenario.spec.ts
test/scenarios/<scenario-id>/internal/
test/invariants/<module-owner>/<responsibility>.invariant.test.ts
test/conformance/<interface-owner>/<interface>.conformance.test.ts
test/vectors/<contract-owner>/<representation>.vector.test.ts
```

Scenario suffixes distinguish in-process/browser execution; adapt to JS/TS and the
native environment. Justified departures preserve ownership, navigation and native
filtering; spelling alone mandates no repository migration. A Scenario file has one
documented root/subtree root without all-ancestor wrappers. Parent Checks stay in
the parent's file. Split independent behavior by preparation/resources/dependencies,
not size; keep an execution's preparation/action/proof together. No import-only
registration. Splitting Tests need not split MD; folders are not IDs.
**Default:** conformance has one interface-owned file and an explicit implementation
matrix. Cross-package test composition depends on implementations, without production
depending back on that composition. Budget Flow owns placement/invocation without a
universal suffix/directory. **Invariant:** native discovery collects intended
declarations without accidental import duplicates; deliberate case/environment
repetitions are explicit. Markers alone do not configure discovery.

Verify affected native declaration names and filters after a title or layout
change that changes native lookup.

**Invariant:** each visible Test exposes or permits recovery of type, full Check
reference, claim and declaration file; distinguish multiple implementations/environments.
Use available line numbers, never as identity. Use the native hierarchy or declaration source for grouping evidence. Apply
[Test identity](identity.md) to recover the reference and find the canonical
definition. Native projects, modules and suites do not necessarily correspond
to authored groups; flattened names and folders alone cannot supply them. Collection proves discovery, not behavior or gap absence. Determine
included declaration states; source/native reporting must account for pending/skipped
declarations omitted by collection before claiming a complete inventory. Automation
needs an observed gap; no mandatory parser/reporter/registry/index/metadata follows.
