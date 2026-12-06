# UI verification

## Verification and completion

Use [proof and environments](../testing/proof-environments.md) for sufficient
observations, boundaries, independent expectations and environment. Match
the observation to the specific UI responsibility:

- Prepared-view-data guarantees use owner results.
- Wiring uses rendered interaction and observed outcome or semantic action payload.
- Disabled, keyboard, and focus guarantees use supported interaction behavior.
- Browser layout, geometry and platform guarantees require the relevant real browser.
- Agreed exact appearance uses visual evidence alongside applicable semantic and
  accessibility evidence.

A screenshot alone proves neither behavior nor accessibility. Recording a platform
method call does not establish its effect. Account for affected supported Slots,
states and environments. Choose semantic interaction points, observable readiness
and isolated state. Story presence and lint success do not establish interaction.
Report confirmed guarantees and missing checks separately.
