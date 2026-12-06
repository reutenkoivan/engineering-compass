# CI and hooks

**Invariant:** CI/hooks implement approved command policy/graph through canonical owners
with required scope, environment, status and evidence. Jobs/shards preserve completeness
and prerequisites. **Default:** prefer sufficient static/native workflow
validation; changed executable workflows also need relevant actual invocation evidence
for triggers, selection, inputs, status and artifact transfer. YAML/string matching is
not execution evidence.

When CI omits required Tests, establish the intended suite and environment at
their canonical owners and verify the affected native selection. Classify any
change to the required evidence or evaluation of its sufficiency.

Scope permissions/credentials to need; follow toolchain version owners. Third-party
GitHub Actions use audited full commit SHAs with readable version explanation; persist
checkout credentials only for actual need. Other platforms use supported equivalents.
Hosted labels may roll; retain actual environment identity when runner software affects
the claim.
