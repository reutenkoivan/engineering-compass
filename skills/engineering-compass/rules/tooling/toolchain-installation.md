# Toolchain and installation

**Invariant:** support ranges, execution pins and installation ownership are distinct.
Available executables do not establish support; conformance runtimes do not become
package managers. **Default:** each accepted install unit has one coherent resolution
owner and canonical lockfile/equivalent respected locally and in CI. Accepted separate
units may have separate owners; convenience does not justify competing resolution.

**Invariant:** reproduction differs from updating. Use native frozen/immutable mode
or equivalent. Manifest/lockfile inconsistency is a defect, not permission to retry
with updates; approved dependency changes may intentionally change resolution. Verify
actual versions, relevant environment differences and reproduction for install-contract
changes, without requiring reinstall for every edit.
