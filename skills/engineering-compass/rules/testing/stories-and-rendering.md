# Stories and rendering

**Contextual choice:** Stories are optional Page-owned projections for concrete docs,
visual or accessibility consumers; they mandate no Storybook. Project canonical Case
inputs/outcomes into UI. Tool render configuration/providers belong to that projection,
not a second semantic Case tree. Stories own no Scenario identity/actions/expectations/
proof; rendering proves no transition/reachability. Tests can reuse render config but
own action/observation/proof. Reference another owner's Case without copying it.
Widget-owned Stories need concrete justification. Under the UI rules, environment
providers do not make controlled templates uncontrolled.

**Default:** keep `stories/<presentation>.stories.tsx` in existing private Page
support and split by coherent presentation. Story folders classify material
and need no barrel. Tool-fixed paths may prevail while preserving ownership.
Use the shared UI support rule for selection, import and delivery boundaries.
