# Skill maintenance

Initial creation and setup can correct their own defects before completion.
Afterward, make changes to skill files in a dedicated maintenance task. A task
already scoped to the change qualifies. In an ordinary task, record the defect,
its impact, and the needed fix, then continue independent work.

## Planning

1. Identify the concrete defect or change, its scope, normative owner, and known
   consequences. Read affected files in full as the subject of maintenance;
   that reading does not enable their rules in the repository. At a link
   to a skill file, state the file's responsibility, reader, and condition
   for reading or execution.
2. Compare current and proposed meaning: scope, normative level, conditions,
   exceptions, capability dependencies, triggers, adopted rules, and approved
   local differences. A small diff or unchanged version label proves no semantic
   equivalence. Find the previous content from an available source. If it cannot
   be established, audit the complete target configuration and expose the unknown
   comparison impact before adoption.
3. Prepare the concrete change and sufficient evidence. Meaning-preserving typo,
   format, or proven link fixes can proceed under this maintenance task's scope
   without asking to approve the unchanged rule again. New duties, changed
   applicability, and conflicts require the corresponding concrete operator
   decision; already granted exact approval remains valid.
4. Identify impacts on legacy bindings, routing, applicability and project
   policy. Use the [Setup audit](skills/engineering-compass-setup/local-rules-audit.md)
   to compare rules and verify the affected policy and enforcement.
   Audit the affected scope and expand to a full audit when the baseline or
   impact cannot be bounded.

## Implementation

Change each norm at its owner, preserve the distinction between Invariant,
Default, and Contextual choice, and reconcile affected projections and examples.
Adding a rule set or changing applicability changes repository policy even
when the root entry stays the same. Use the repository semantic policy change
process and update the Context Map, affected owners and routing probes in the
same adoption. Retain the effective current rules until the coordinated
semantic transition is ready; mixed files from incompatible
revisions are not a complete update. Updating the skill does not authorize a
repository-wide code migration.

Verify changed file format and links, coverage of the accepted meaning,
project precedence, legacy transitions, and the affected behavioral probes. A shared
routing change requires broader isolation and composite-task probes. After
verifying correctness, compare context cost for equivalent tasks. Distinguish
human cognitive load from model input cost, use exact available metrics and
label approximations. Keep measurement reports outside runtime instructions.

Finish by reporting the changed guarantee, proof, affected configuration, and
remaining limitations. Ordinary tasks do not search for a new revision or change
the skill as incidental cleanup.

## Plugin releases

Bump the version in [plugin.json](plugin.json) when publishing changes to the
installed skills.
Append the matching row to Update's
[release map](skills/engineering-compass-update/release-map.md), including
releases with no migration files. Name its predecessor and the newly
introduced migration files in order. Preserve published rows and bindings.

Verify installation and marketplace upgrade from a Git-backed catalog in an
isolated Codex configuration. Verify that relevant tasks can discover the
global skill in a repository with self-contained rules and that the project
rule wins a genuine conflict. In a repository with a legacy binding, verify
that Update checks the installed package and offers explicit Setup for the
project transition.

The original channel bootstrap used the manual Deliver plugin workflow on
`main` with tag `v0.1.0` and expected release head `missing`. Verify that a
release introducing an adoption change has reached `release` before assessing
the migration against a live installation.

The **Validate plugin** check runs on every PR to `main`. Require that check
and up-to-date branches before merging. A push to `main` creates a version
tag only when the package changes. Keep `v*` tags protected from changes
and deletion and protect `release` from force pushes. Verify repository
settings allow the Actions token to create a version tag and append a
delivery commit in the intended jobs.

For a pause, add `# Skip release: <reason>` and comment out the entire
automatic `deliver` job in `plugin-release.yml`. Keep the manual delivery
workflow available. Before manually delivering a rollback, let eligible
old pushes reach the candidate upload or finish publication before
cancelling their runs. Confirm that old runs capable of delivery are
terminal and keep their old delivery configurations out of retries while
paused. Cancellation can also interrupt publication. Check the tag, the
GitHub Release, and the delivered version separately.

Recover interrupted publication by dispatching **Plugin release** on
`main` with the eligible original push's run ID. Recovery verifies the
candidate evidence uploaded before publication and performs publication
only. Retain that artifact until publication is confirmed. If the run
stopped before the candidate upload or the artifact expired, report
publication as blocked pending trusted evidence of that exact eligible
push. A newer push with the same version cannot supply that evidence.
While paused, deliver a confirmed version by dispatching **Deliver plugin**
on `main` with its tag and the observed current `release` commit. Uncomment
the automatic job to resume delivery for future runs. Versions published
during the pause are available for manual delivery.

## Migration records

When a change requires repository edits or a material operator decision,
include a record in `skills/engineering-compass-update/migrations/` in the
same published change. Review rule meaning, applicability, routing, local
policy, and enforcement for coverage. For meaning-preserving edits, verify
compatibility and record the release rationale in the change review.

Use a stable kebab-case filename including `.md` as the ID. Begin with a
fenced JSON block containing `depends_on`, an array of migration filenames.
Describe applicability, required state, decision impacts, changes, and proof
in the Markdown body. Use the
[initial migration](skills/engineering-compass-update/migrations/record-approved-revision.md)
as the format example. Keep published records immutable and append follow-ups
for corrections. The release-map row owns introduction and ordering. Compare
the actual candidate and intermediate published releases with the previous
map and records before delivery. Verify dependency order, applicability, and
coverage of required repository decisions. Run
`python3 -B -m unittest discover -s tests` from the maintainer checkout to
validate the map and records.

## UI pattern catalog

When editing the [UI pattern catalog](skills/engineering-compass/rules/ui/pattern-catalog.yaml),
use its identity rule. Verify a single YAML document, unique keys and IDs,
textual scalars, required fields, valid internal links and reciprocal
compatibility. Keep references local-first through textual descriptions and
search terms. Verify candidate selection with independent expectations for
multiple matches, one match and no match. Repeat a scenario with only the
product-category label changed and compare the outcome. When source hints
change, verify retrieval and distinguish what was found from what still needs
evidence.
