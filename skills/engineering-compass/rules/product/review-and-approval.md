# Product review and approval

## Scope and endpoints

**Invariant:** semantic work follows the dependencies below. An agreed
planning-only result ends at the requested readiness, review or approval
boundary. Approved implementation work proceeds through review of the actual
change within its authorization. The required current approvals authorize
dependent work in scope without a separate general approval to start it.
Mechanical work and preservation refactoring
use their applicable owners, with established guarantees as facts.
Classify a discovered semantic change by its consequences.

Read-only investigation can prepare a decision. An experiment involving code
requires a question, bounded scope, verification method, conditions for
using the result and applicable approval. An approved plan can cover an
experiment and implementation under explicit conditions. Prototype success
alone establishes no supported contract. Use artifacts proportionate to the
consequences and uncertainty, including a concise message with source links
when it suffices.

## Conditions for valid results

| Result | Required basis |
| --- | --- |
| Business basis ready for review | Material decisions about the intended outcomes and guarantees are resolved. Unknown intent, mechanism and proof remain distinguishable. |
| Approved business basis | Independent review for meaning, completeness and contradictory outcomes, material findings addressed, and explicit operator approval of the current reviewed business basis. |
| Complete architecture plan ready for review | The current independently reviewed and approved business basis. A complete first plan is prepared autonomously before asking for an architecture choice. It gives a viable recommendation, scenarios, ownership, interfaces, transition and sufficient planned proof. Resolve any unknown fact that could alter viability or the recommendation. |
| Approved architecture plan | Independent review of the complete current plan against the approved business basis. Assess coherence, boundaries, contracts, ownership, lifecycle, dependencies, alternatives, transition and evidence limits. Address material findings and obtain explicit operator approval of the complete reviewed revision. |
| Combined basis ready for cross-cutting review | The current independently reviewed and explicitly approved business and architecture bases. |
| Approved combined basis | A ready combined basis. Independent assessment traces business guarantees through architecture and evidence, including negative and early terminal results, side effects and behavior introduced by the design. Check coverage in both directions. Address material findings and obtain explicit operator approval of this combined basis. |
| Implementation ready for change review | An identifiable actual candidate against the approved combined basis, current evidence, and bidirectional trace from planned guarantees, mechanisms and proof to the change and back to scope. Reuse proportionate existing artifacts and refresh invalidated evidence. |
| Completion of a semantic implementation request | Independent review of the actual candidate against applicable standards and approved scope, including uncommitted, untracked and deleted sources. Current proof, addressed material findings, reconciled causal consumers, and truthful implemented, verified, pending and external outcomes. Commit, pull request and publication actions have their own scope and authorization. |

Report cross-cutting review readiness and combined approval separately.
Once both current bases are approved, acknowledge that entry to cross-cutting
review is satisfied even when its assessment identifies a material finding.
An unresolved material finding blocks combined approval and dependent work.

For a status question about a current candidate, close the requested
implementation when the supplied facts establish current proof and independent
review with all material findings resolved, and identify no outstanding
in-scope prerequisite. Apply consumer reconciliation where the change has
affected consumers. Name any concrete open issue or evidence gap that keeps
the request open. Record the completion status in the current reply.

## Review and approval validity

**Invariant:** an applicable independent review requires at least two eligible
reviewers in separate contexts for the same candidate and basis. Require
the full specified complement for each assessment, including verification
of the synthesis, even when more than two are required. Reviewers
are distinct from each other and from its authors, including co-authors of
the exact subject. Each receives the complete current candidate, known
uncertainties, applicable requirements and access to canonical facts.
Pre-implementation review distinguishes planned evidence from actual
evidence. Review findings and proof limits carry through a checked synthesis.
When a required branch is unavailable, its transferable packet keeps the
review outstanding while independent authorized work may continue. An
author's analysis can supply evidence for those reviewers.

Use a completed result from an earlier review policy when its recorded
rules, scope, subject and basis still apply, unless an approved transition
explicitly reopened it. A new or reopened review uses the current applicable
requirements for its own subject. For a dependent review, assess the
validity of each prerequisite on its recorded basis.

A completed review can report material findings about a candidate. A
dependent approval or completion that requires those findings to be
resolved awaits their disposition. Internal checks of a recommendation
support the recommendation itself. A formal Product review and explicit
operator approval are separate results at their applicable stages.

**Default:** distinguish requirement violations, missing evidence/questions,
and optional improvements. A preference does not change a rule's level.
Material findings identify the decision, applicable
requirement or fact, consequence and basis. **Invariant:** address each
material finding by correction, evidence or reasoned disagreement before a
dependent approval or completion. A violation of an Invariant requires
correction, disproof or an explicit change at its owner. Present unresolved
material differences and missing material proof truthfully. **Contextual
choice:** the operator can choose among valid alternatives with known
consequences without reviewer consensus.

**Invariant:** approval belongs to the complete independently reviewed
revision and to its stated scope. A choice of direction authorizes that
revision work and leaves approval of the complete revised plan open.
Material changes to problem, scope, responsibility, significant dependency,
contract, guarantee, lifecycle, consequence or evidence invalidate their
dependent results. The earliest affected basis must be current before
dependent work, review and approval. Reuse unchanged decisions, approvals
and evidence. Compare actual changes with the approved basis to distinguish
correction, approved conditional branch and invalidation. A wording correction
or internal detail inside supported guarantees preserves matching approvals.
