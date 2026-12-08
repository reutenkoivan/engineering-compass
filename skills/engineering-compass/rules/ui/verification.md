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

## Interaction observations

- For a material finding, identify the user's action and observed consequence.
  After a failed save, check actual focus, the keyboard retry and preservation
  of entered values. Claims about a broader cause need their own observation.
- When sticky UI can obscure focus, traverse both Tab directions at supported
  narrow width and zoom. Observe the actual focused element and its visibility
  after scrolling.
- For an important asynchronous status, check its semantics and actual
  announcement with the supported browser and screen reader. For a status
  that leaves focus in place, observe focus before and after and exercise the
  next action. Re-rendering the same outcome should avoid another announcement.
- When a rendered control precedes client readiness, delay initialization and
  try the first action. An available action has its promised effect once.
  An unavailable action communicates its status and leaves no delayed effect
  from the early attempt. Verify that allowed early input survives readiness,
  then that the first allowed action after initialization has its effect once.
- When delayed content can shift an action, delay that content at a supported
  width and observe which action actually occurs before and after the change.
