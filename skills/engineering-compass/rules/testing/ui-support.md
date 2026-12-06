# Shared UI test support boundaries

Verify that affected support is outside Test collection unless it authors
Tests. For layout, import, discovery and artifact changes, select Tooling
when a widened mapping could expose runner or Story support, even if the
support's contents are unchanged. Preserve semantic owners of Cases and Tests.

**Invariant:** production UI may import plain selector data, not Page Objects, runner
fixtures or Stories. Fixtures compose Page Objects; Tests use Cases and own proof;
Stories compose Cases/rendering through narrow interfaces. Importing Case data registers
no Tests/lifecycle; executable Tests are not Case entries. Production/runner/Story
environments remain distinct with actual dependencies for each consumer. JSON is not
required. Page-private ownership grants no cross-package private access: use allowed
entries even in private workspaces; agree external testing APIs as contracts. Check
entries/dependencies/discovery/artifacts for accidental runner/Story exposure through
broad mappings. Deliberate Story builds are distinct artifacts; production markup may
retain IDs, and archived source is not automatically public. No mandatory stripping
checker or declaration suite follows.
