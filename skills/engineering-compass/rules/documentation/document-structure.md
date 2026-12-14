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

**Invariant:** trace the reader's question through the entry and links
available in their revision to the answer or verifiable result. For
instructions give required versions, permissions, prerequisites and material
risks before the dependent step. Show the expected outcome, verification and
applicable recovery. Distinguish verified behavior, intent and gaps. When
a system barrier forces a workaround, describe its cause and limits and
propose a correction for its owner separately from reader instructions.
Never recommend unsupported actions, even as a fallback.

**Default:** where helpful give a minimal example through an entry supported
for that audience. Check it in an authorized reader environment or state
what remains unverified.

### Changing a published specification

For a material change to a delivered, versioned contract, use a concise
delta when it helps readers identify the change. Link the governing revision
and affected criteria, including relevant guarantees that carry forward.
Indicate the current contract for each affected scope before activation and
during partial delivery. Update the canonical description for the scope
whose delivery has been confirmed. Keep full statements at their owners.

For example, link a changed export deadline and the preserved read-access
rule to their exact sections in the baseline. During a staged rollout, show
which consumers still use that baseline. Compare with a diff plus a short
explanation on the same change when the format's benefit is uncertain.
Measure reading volume, added text, time to find the answer and errors about
the effective contract.

### Onboarding through a working entry

For an onboarding guide, choose one relevant task and trace a confirmed,
supported entry to an observable result. Introduce each necessary concept
where the task encounters it and link the responsible code, schema or
configuration. For example, follow a [Compass Setup request](../../../engineering-compass-setup/SKILL.md)
to the audit and the project-write prerequisite. Include the outcome where
the audit finds no changes are needed. Keep links in the delivered set.
