# UI verification

## Verification and completion

**Invariant:** evidence distinguishes a concrete defect in our implementation or
composition. Prepared props, wiring, and browser outcomes are distinct observations.
**Default:** exercise the highest practical production interface in the smallest
sufficient real environment with existing tools:

- Prepared-view-data guarantees use owner results.
- Wiring uses rendered interaction and observed outcome/semantic action payload.
- Disabled, keyboard, and focus guarantees use supported interaction behavior.
- Browser layout/geometry/platform guarantees require the relevant real browser.
- Agreed exact appearance uses visual evidence alongside needed semantic and
  accessibility evidence.

A screenshot alone proves neither behavior nor accessibility; recording a platform
method call does not prove its promised effect. Expectations stay independent.
Prove our wiring/configuration/dependency use rather than provider internals. Cover
affected supported Slots, states, and environments sufficiently without a suite
per component or automatic Cartesian product. Keep duplicate lower evidence only
for a distinct important guarantee/failure mode; preserve sufficient evidence
through customization changes. Use semantic interaction points, observable readiness,
and isolated state. Story presence and lint success are not interaction proof.

State confirmed
guarantees and missing checks separately. Browser evidence requires a sufficient
environment.
