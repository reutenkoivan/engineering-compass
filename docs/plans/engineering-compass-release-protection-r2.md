# Simplified R2 for Engineering Compass

Approved 6 December 2026 for `reutenkoivan/engineering-compass` (repository
ID `1469851372`). GitHub Actions runs validation. The repository owner
`reutenkoivan` (user ID `37533785`) merges, publishes and delivers. For
interrupted operations, Git refs and the GitHub Release give the owner
the current state.

## GitHub rules and cutover

- Require an up-to-date pull request and `Validate plugin` from GitHub
  Actions (integration ID `15368`) on `main`. Allow merge commits.
  Preserve separate history rules that prohibit deletion and force pushes.
- Restrict updates to `main` and `release` to the owner through pull
  requests. In `R2 owner delivers release`, give the owner the
  `For pull requests only` bypass mode for the existing `Restrict updates`
  rule. The independent history rules still prohibit branch deletion and
  force pushes. Restrict version tag creation to the owner and protect tags
  from updates and deletion separately. Use immutable releases for future
  published assets where the repository supports it.
  [GitHub ruleset bypass modes](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository#adding-bypass-permissions)
- First merge the read-only validation workflow in a PR outside
  `PACKAGE`. The bootstrap test merge has one `Validate plugin` job.
  Retire the legacy publication and delivery workflows, including their
  old runs, before merging the first package. Check that they are disabled
  and that their previous runs have reached a terminal state.
- After a confirmed delivery and installation update, remove retired
  workflows and obsolete script entry points. Keep the scripts that
  validate package identity and construct the release channel from a tag.
  [GitHub workflow retirement](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows)

## Release commands and evidence

1. Check the current PR head, base and synthetic merge. Verify that the
   active validation workflow tested that PR and exact merge SHA and ran
   the repository checks. Merge the exact head. Read back the actual
   `main` merge and compare its parents and full tree with the tested
   merge.
2. Verify the candidate's package, version, append-only release map and
   published migrations. Confirm that the published predecessor's
   package matches the actual merge base. Publish a verified tag for
   the exact merge SHA. A pre-existing tag or Release must refer to that
   same commit and version. Run
   `python3 -B .github/scripts/release.py publish <merged-main-sha>` from
   the maintainer checkout.
3. Run `python3 -B .github/scripts/release.py prepare-delivery <tag> <expected-release-sha>`.
   The script builds the channel tree from the published tag and checks
   the observed base. It pushes a generated commit to a delivery branch
   and opens a draft pull request with base `release`.
4. The owner handles one delivery at a time. Immediately before merging,
   confirm that the pull request targets `release`, the base is still
   the recorded SHA from the pull request, and the head is the prepared
   commit. If the base moved, close the stale pull request and prepare
   the delivery again against the new base. Merge the exact reviewed head
   using a merge commit. GitHub's merge API can pin the pull request
   head SHA. The owner is responsible for serializing merges and checking
   the channel base. Run
   `python3 -B .github/scripts/release.py verify-delivery <tag> <merged-release-sha>`
   to check the actual channel tree. A rollback follows the same pull
   request and verification steps with an earlier published tag.
   [GitHub pull request merge API](https://docs.github.com/en/rest/pulls/pulls#merge-a-pull-request)
5. Run Engineering Compass Update from the existing installation type.
   Verify the active source, version, snapshot and complete installed
   package.

If a package fails before publication, the owner corrects it or restores
the previous package through a pull request. On an interrupted write,
read the exact PR merge, tag, draft or published Release, and channel HEAD
before repeating the operation. The private control repository and separate
release journal from the earlier R2 draft are superseded by this procedure.

## Migration handoff proof for 0.7.0

Before preparing delivery, the owner reads the actual published 0.7.0
Release notes, both after initial publication and after recovery. Verify
the migration link resolves to the record at the confirmed tag and that
its Setup link reaches `setup.md#audit-and-agree` in that package.
Treat an absent Release, missing link or invalid target as an outstanding
handoff and resolve it before continuing delivery.
