# Test identity and Check references

Use the [canonical Check](../behavior/checks.md) for its meaning and address.

## Type and identity

**Default:** one leading marker names the main proof organization:

| Marker | Purpose |
| --- | --- |
| `[s]` | Scenario behavior at the highest practical interface, in process or browser. |
| `[f]` | Narrow-owner invariant that Scenario evidence cannot distinguish or needs disproportionate cases to prove. |
| `[c]` | Independently specified contract across implementations/environments; one implementation is not another's oracle. |
| `[v]` | Contractual exact bytes, wire representation, canonical form or identity; equality alone is insufficient. |
| `[b]` | Production operation with controlled input, agreed method and independently agreed threshold. |

A Scenario's invariant stays `[s]`; no `[i]` exists. **Contextual choice:** at an
intersection preserve a valid main-organization choice; no universal `[c]`/`[v]`
precedence or duplicate Test for another marker. Typechecking, artifact/config
inspection, readback and delivery checks may be Verification without invented
Scenarios/markers. Threshold-free measurements are diagnostic, not `[b]`; a marker
authorizes no new infrastructure.

**Invariant:** use one space between marker and ID block, then a short expected-behavior
statement. IDs reference canonical documentation definitions. The referenced
Check sustains the Test's claim for its stated conditions and environment.

```ts
describe('[[save-document]] Save document', () => {
  test('[s] [[draft-preserved]] failed save preserves the draft', async () => {
    // Arrange, act, and prove this guarantee.
  })
})

// An independent non-Scenario Test uses its complete reference.
test('[f] [[revision-order#stale-rejected]] rejects an older revision', () => {
  // Arrange, act, and prove this guarantee.
})
```

Grouped Tests use local `check-id`; the nearest ID-bearing `describe` supplies its
category. Scenarios require `describe`; nested Scenario groups only combine child Checks
and reflect the documented tree. Outer IDs name ancestors. Use the category
address defined by Behavior, without inserting intermediate State IDs. Titles
own references. Recover a full reference by combining the category from the
nearest applicable ID-bearing group with the local Check ID, or read the
complete address from an independent declaration. Native hierarchy or source
supplies the grouping evidence.
