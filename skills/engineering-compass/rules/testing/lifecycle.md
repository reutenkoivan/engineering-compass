# Evidence lifecycle

## Missing proof

**Invariant:** every accepted Scenario Check/path has a concrete native Test or Todo;
required missing automation has a Todo. `At` invents no entry; intermediate States
do not automatically need Tests. Pending declarations retain marker, ID, specific
claim/case and required `describe`, not generic Scenario Todos. Use native forms such as Vitest
`todo` or Playwright `fixme` with a reason, without normalization wrappers/metadata. Skips
disable existing evidence, not create Todos; temporary skips have visible reasons and
unexecuted proof. Distinguish nonapplicable combinations from required unavailable
environments. Missing non-Scenario proof uses its pending type/reference; unrun
Verification is reported without invented Tests. No hypothetical placeholders.

Omission, empty bodies, collection and passing subsets do not close gaps. Execute proof
or accept a requirement change, not deletion/exclusion/skip. Report passed, failed,
pending, skipped and unexecuted separately, even for one Check. Stale models, defects,
missing proof and unknown results differ. No status MD/coverage registry is required.

## Reconcile evidence

**Invariant:** either a Scenario-tree change or a Test change independently
triggers evidence maintenance. Preserve accepted guarantees and truthful
completion. **Default:** review the affected guarantees and conditions,
prerequisites, neighbors, resources, consumers and supported environments.
Determine the affected declarations and evidence by meaning and references.

A replacement preserves every relevant guarantee, condition, environment and
distinguishing regression. Equal IDs, counts and green runs do not establish
that property alone. Reconcile declarations, Cases, preparation, observations,
environments and layout with the canonical model. Changed behavior needs its
target Markdown before implementation; a cosmetic Test change can keep it.

Require native collection for affected declaration, layout or discovery
changes, and enough executed evidence for affected guarantees. Preserve
applicable project gates. Remove obsolete support, data, references and Todos
with their consumers accounted for. Unknown use remains an open question.
