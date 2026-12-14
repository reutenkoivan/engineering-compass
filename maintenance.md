# Skill maintenance

Initial creation and setup can correct their own defects before completion.
Afterward, make changes to skill files in a dedicated maintenance task. A task
explicitly authorizing that change qualifies. Topical relevance to
maintenance alone grants no edit authority. In an ordinary task, record the defect,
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

Use the [owner-operated release procedure](docs/plans/engineering-compass-release-protection-r2.md).
Before changing the installed package, merge validation and release-control
changes separately from `PACKAGE`.

Bump [plugin.json](plugin.json) and append the matching row to the
[release map](skills/engineering-compass-update/release-map.md). Preserve
published rows and migration records. Run
`python3 -B -m unittest discover -s tests`. For structural changes, verify
installation and update through an isolated Git-backed catalog and verify
discovery of the exact package. A legacy project binding requires explicit
Setup for affected project changes.

Require `Validate plugin` on an up-to-date PR. The owner confirms its
tested merge, merges the reviewed head, and verifies the resulting
`main` commit before creating its version tag. Release and delivery are
separate owner operations. Prepare the package from the published tag
against the expected previous `release` SHA and open a delivery pull request
into `release`. The owner checks the base and generated package and merges
the exact reviewed head. Verify the merged package before updating installed
copies.

If publication or delivery stops, read the actual tag, Release and channel
before repeating an action. A rollback is a delivery pull request for an
earlier confirmed tag. Remove retired workflows and legacy script
entry points after confirmed delivery and verification, once active callers
have moved.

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
use its identity rule. Require one `selection_policy` mapping and the
`screen_archetypes`, `layout_navigation_patterns` and
`interaction_workflow_patterns` sequences. Each pattern has textual `id`,
`name` and `name_origin`, and sequences for `problems`, `prerequisites`,
`constraints`, `contrasts` and `sources`. Optional `exclusions` list textual
conditions. Each contrast has a target `id` and textual `distinction`. Each source
has textual `kind`, `description` and textual `search_terms` entries.
Source text such as `entry` or `title` helps retrieval. Optional `aliases` and
`compatible_with` list names and pattern IDs. Verify a single YAML document, unique keys and IDs,
textual scalars, required fields, valid internal links and reciprocal
compatibility. Keep references local-first through textual descriptions and
search terms. Verify candidate selection with independent expectations for
multiple matches, one match and no match. Repeat a scenario with only the
product-category label changed and compare the outcome. When source hints
change, verify retrieval and distinguish what was found from what still needs
evidence.
