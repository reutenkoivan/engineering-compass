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
- Restrict updates to `main` to the owner through pull requests. Restrict
  updates to `release` and version tag creation to the owner. Protect version
  tags against updates and deletion separately. Keep the delivery branch
  fast-forward-only. Use immutable releases for future published assets
  where the repository supports it.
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
3. Compare the expected and observed `release` HEAD immediately before
   delivery. Build the channel tree from the published tag. Append a
   fast-forward delivery commit against that exact previous HEAD. Read
   back the actual branch, catalog, manifest and skills. Apply the same
   expected-HEAD check to a rollback to an earlier published tag. Run
   `python3 -B .github/scripts/release.py deliver <tag> <expected-release-sha>`.
4. Run Engineering Compass Update from the existing installation type.
   Verify the active source, version, snapshot and complete installed
   package.

If a package fails before publication, the owner corrects it or restores
the previous package through a pull request. On an interrupted write,
read the exact PR merge, tag, draft or published Release, and channel HEAD
before repeating the operation. The private control repository and separate
release journal from the earlier R2 draft are superseded by this procedure.
