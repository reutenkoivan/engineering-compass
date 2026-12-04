# Document structure and ownership

## Document ownership

**Invariant:** detail belongs to the narrow stable contract owner; transfers move it
and repair navigation, not copy it. A README is a truthful concise entry, not another
specification. **Default:** root docs cover availability/setup/structure; part docs
purpose/use/inputs/responsibility/local material proportionally. Keep current norms
and rationale in the main read set, history/rejected prototypes outside it.
Distinguish implementation, accepted intent and open questions. Exact schemas/exports
stay executable knowledge. Behavior's MD-first workflow maintains intent
and reconciles temporary divergence. Adopt glossary filenames, lifecycle tags,
`Implements` syntax or GitHub workflows through their applicable owners.

## Structure and reader navigation

**Default:** structure documentation by purpose, readers, their questions and
needed actions. Group related meaning, order explanation by understanding and
state actual action prerequisites. Disclose conditional detail through meaningful
links when the resulting route retains sufficient explanation and navigation.
**Contextual choice:** sections, names and templates follow the document's role;
a mandatory format needs concrete reader/navigation benefit. A checker enforcing
a template does not itself establish that benefit.
