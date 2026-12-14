# Integration verification

## Verification and completion

Apply [proof and environments](../testing/proof-environments.md) to the
owned guarantee, including any CI evidence used for it. Distinguish verified
consumer use, provider behavior, and an open or unexecuted obligation.

For provider mapping, use native observations that distinguish our
transformation, configuration or composition at the boundary in scope.
A canned conflict can prove mapping. Evidence that a write precondition
was sent must observe that condition at the supported boundary. Calling
`close` or `commit` is separate from observing the effect and final state at
their owner. Use a real provider environment when the claim depends on
actual runtime composition or support that a controlled boundary cannot prove.

When testing an uncertain write, observe physical sends below any automatic
retry. For unsafe repeats, exercise each affected entry and call the
operation owner directly while the first call is pending and again after
confirmation is lost. Check that neither path causes another send. Run
these probes against an isolated transport. Report the additional sends
for each entry and the direct owner call separately for both states.
Mark any unobserved combination as unverified. A total send count alone
cannot establish which repeats were exercised.

If the latest state could come from another writer, include a case where
that writer produces the expected value. Verify it cannot confirm the
original attempt or unlock dependent work. A missing recovery method
leaves confirmation unproved.

If a consumer guarantee needs dedicated declaration proof, apply
[declaration evidence](../testing/declarations-artifacts.md).
