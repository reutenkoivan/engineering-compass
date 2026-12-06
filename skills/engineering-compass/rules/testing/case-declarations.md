# Case declarations

**Invariant:** authors choose guarantees, input classes/boundaries, actions and independent
expectations. Property-based discovery is outside this approach; a seed proves no
authorship. Independent cases need native Tests with independent reporting/filtering/
retry/cleanup, not loops inside one Test. Preparation, causal-sequence and indivisible-
guarantee loops are allowed. **Default:** explicitly declare one to three semantically
different cases; use declaration-time `for...of` for homogeneous authored object records.
More than three does not require a table. **Contextual choice:** Vitest `test.for` suits
genuinely tabular matrices or required parameterized TestContext. `test.each`, positional
tuples, printf placeholders, tagged tables and custom registration are not the convention.
Justify another runner's native facility rather than installing Vitest. Every generated
declaration retains marker, ID, claim and meaningful case name, not index/random identity.
**Contextual choice:** bounded generation removes demonstrated boilerplate under authored
constraints, without discovering guarantees or deriving expectations from the subject.
Prefer explicit data/narrow builders. Extract Case constraints; materialize execution
outside Cases. Seeds are deterministic/isolated; failures expose needed reproduction
data without dumping every run. Generator dependencies need their own justification/approval.
