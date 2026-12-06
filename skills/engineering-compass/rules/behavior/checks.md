# Checks

A Check identifies a guarantee in its documented scope. Its address is
`category#check-id`. The category is `scenario-id` for a Scenario root,
`scenario-id/state-id` for a Scenario State, or the independent category ID.
Each category has one canonical definition in the repository. Tests refer
to the address and may share it only when they prove the same guarantee.

## Scenario Checks

Use the [Scenario Markdown grammar](scenarios.md#markdown-grammar) and these
criteria for the canonical definition.

**Default:** place a Check in the narrowest category that expresses its complete
guarantee. A state result belongs to that State; a guarantee shared by branches
belongs to their nearest common ancestor, possibly the Scenario root.

**Invariant:** category is the definition's address, not an inferred execution
path. `Guarantee` states the property or references a specific fact at its owner.
It does not duplicate the whole contract, setup, observation mechanism, or oracle.
**Contextual choice:** use `At: [[scenario-id/state-id]]` for a property at a state,
or `Paths` containing explicit Entry/Target pairs for a path/transition guarantee.
List all covered semantic paths for a shared guarantee. Add `Conditions` when
events, applicability, or alternative guarded edges need clarification; a unique
State chain need not identify a unique edge choice. Use existing definitions
instead of new transition IDs or a second edge list.

Root Checks still refer to real States. `At` does not waive preparation; Entry
does not create a private pause/resume seam. Concrete input values and environment
combinations belong to evidence. One Check may have several proofs; Paths count,
Checks count, tests count, and assertions count are different quantities.

**Default:** semantic kebab-case IDs identify the subject, not a revision or tree
position. Preserve identity across human renaming, moving MD, and evolution of
the same responsibility; explicitly rename an ID that became misleading.
**Invariant:** a different responsibility/guarantee needs its own identity; never
reassign an old ID to unrelated meaning. Keeping an ID does not prove behavior
unchanged. A State moved within its Scenario keeps `scenario-id/state-id` when
identity is preserved; review edges, Check scopes, and affected test nesting.
Moving a Check between categories changes its full address even if its local
`check-id` stays the same. Rename, split, merge, or delete definitions together
with causal references, scopes, declarations, and navigation. Confirm ownership
transfer or removal before deletion; no automatic legacy aliases.

## Independent Checks

**Default:** define Checks in existing MD at the narrow semantic contract owner,
or create a meaningful document there; no universal directory or file-per-Check rule.
Adapt heading depth, retaining this grammar:

```markdown
## Checks [[revision-order]] — Revision order
### Check [[revision-order#stale-rejected]] — Reject stale revision
- **Guarantee:** An older revision cannot replace the current revision.
- **Conditions:** The current revision has already been committed.
```

Conditions appear only when needed. IDs use semantic kebab-case, not ordinals/versions.
Invariants belong to modules, conformance to interfaces, Vectors to formats, budgets
to the operation/method owner's Flow. Reference executable schemas, values and
measurement configuration instead of copying them. Marker, runner, implementation
and execution do not define Check identity; retaining an ID proves no semantic stability.
**Invariant:** align definitions, guarantees, scopes, declarations and references;
never reuse an ID for another meaning. Independent Checks need no artificial States
or `At`/`Paths`. Treat evidence for a Scenario subject as Scenario evidence
regardless of marker or documentation form. Use the canonical Check for its
meaning, scope and address.
