# Product request process

## Request process

**Invariant:** process semantic work through business planning, business review,
architecture planning, architecture review, cross-cutting review, implementation,
and change review. Select their files through the stage registry in Product.
The first five stages are planning; the last two are implementation. Scale
artifacts to consequences and uncertainty; a concise
message with owner links can suffice. No template, document count or file layout
is required. Verify mechanical work and structural refactoring that preserve
established meaning through their applicable owners. Use agreed guarantees as
facts when checking preservation. Classify any discovered Product change on its
own consequences.

A plan-only request ends at its requested reviewed/approved planning result.
An implementation request proceeds after the required approvals without another
generic permission to switch vectors. Read-only investigation can prepare a
decision. An experiment involving code first has an explicit question, bounded
scope, verification method, conditions for using its result and needed approval.
An approved plan can cover an experiment and implementation under explicit
conditions. Prototype success does not establish a supported contract.

## Review handling and invalidation

**Invariant:** each reviewer is separate from the proposal author. Give it the
current proposal, known uncertainties, and access to canonical facts
and applicable requirements. Apply the same classification to reviews;
full conversation history is not automatically needed. Pre-implementation review
uses planned versus actual evidence honestly and requires no hidden product
implementation. If a separate reviewer is unavailable, prepare a transferable
review packet, identify the outstanding step and continue independent authorized
work; self-review does not satisfy it.

**Default:** distinguish requirement violations, questions/missing evidence and
optional improvements. Each material finding identifies the decision,
requirement/fact, consequence and basis. Preferences do not turn Defaults into
Invariants. **Invariant:** address every material finding by correction, evidence
or reasoned disagreement; give the operator the current basis and unresolved
material disagreements. An invariant violation must be fixed, disproved or
resolved through an explicit change to its owner. Missing material proof stays
visible. **Contextual choice:** the operator may choose between valid alternatives
with known consequences without requiring AI consensus.

**Invariant:** material invalidation returns to the earliest affected stage and
repeats the affected reviews and approvals before dependent work. This includes
changed problem/scope, responsibility, significant dependency, contract,
guarantee, lifecycle, material consequence or evidence basis. Reuse sufficient
unchanged decisions, approval and context. A wording correction or private detail
within approved guarantees does not restart the process merely because a file
changed; an old verdict does not approve newly invalidated meaning.

A new direction in an architecture agreement round returns to the earliest
stage it changes. Revise affected architecture decisions and repeat independent
architecture review when the architecture basis changes materially. If the
approved business basis changes, repeat its affected planning, review, and
approval before dependent architecture work. A choice of direction guides the
revision. Approval applies to the complete reviewed revision.
