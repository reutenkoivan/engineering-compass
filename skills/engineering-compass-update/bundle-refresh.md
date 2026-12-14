# Synchronize the global installation

Resolve the active global package that supplies the invoked Update. Confirm
the enabled marketplace package or the discoverable Git checkout and record
its path, source, and version. If discovery is ambiguous, resolve it before
changing the installation. Keep the existing installation type. Use
`https://github.com/reutenkoivan/engineering-compass.git` and the
`refs/heads/release` branch. The target is the branch snapshot's `plugin.json`
and `skills/`. Keep the selected snapshot fixed through readback.

If the installation still needs to move to the release channel, follow the
[delivery migration](migrations/migrate-to-release-channel.md) for
preparing and switching the global installation. Preserve prior rule sources
still used by projects. Project edits go through explicit Setup. Follow the
record's approval requirements for changes to the installation route and
cleanup. Use this document's snapshot and readback to verify that transition.

## Codex marketplace

Fetch a shallow copy of `release` in a staging directory outside skill
discovery. Confirm that the configured Engineering Compass Git marketplace
tracks `release` at the publisher. Refresh that marketplace:

```sh
codex plugin marketplace upgrade engineering-compass --json
```

Read the result and resolve the enabled plugin in
`codex plugin list --json` from the same Codex configuration. Use the
installed package it identifies for readback.

## Git installation

Confirm that the discoverable checkout is on the publisher's `release`
branch. If it contains local changes, report them and stop before the
fast-forward. In that checkout fetch the branch and record the target commit:

```sh
git fetch --no-tags origin refs/heads/release
git rev-parse FETCH_HEAD
```

Fast-forward with `git merge --ff-only <recorded-commit>`. Verify that
`HEAD` equals that commit. A rollback delivered in a new `release` commit
uses the same fast-forward and verification.

## Readback

Verify that the active package's `plugin.json` and complete `skills/` tree
match the selected snapshot, including file paths and contents. Include the
Workflow entry and index, coordinator procedures, nested task contracts,
operator components and any compatibility files in that snapshot. Report the verified version, installed path, and
snapshot commit on success. A fresh
Codex chat discovers the updated package.

If the source, refresh, discovery, or comparison fails, report the observed
state and the failed check. If `release` moved during a marketplace
refresh, verify one new snapshot against the actual installation before
reporting success or an unresolved mismatch. Update operates on the global
installation. Project rules and bindings are handled by explicit Setup.
