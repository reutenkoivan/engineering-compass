# Principles

## Philosophy

Reduce cognitive load. Make responsibilities easy to find, behavior easy to
understand, and the consequences of change easy to trace. The file tree is
part of navigation. A module groups a coherent responsibility, and a directory
may instead classify material. Consistent decisions under the same conditions
let people transfer their understanding.

Start with meaning, responsibility, and the intended guarantee. Keep canonical
knowledge with its owner. Distinguish dependency direction, reading order, and
execution prerequisites. Justify mechanisms and abstractions by the concrete
problem and their obligations. Evaluate readability alongside reliability and
performance. Use evidence that demonstrates the exact property and its limits.

## Normative meaning

Determine applicability and follow project precedence defined at the Compass
entry. Keep each applicable requirement, its rationale, conditions, exceptions,
and evidence together with its owner. Use the same rule in planning and
implementation.

- **Invariant:** holds whenever its scope applies.
- **Default:** the normal choice. A departure identifies the concrete case and
  preserves the rationale. A checker must allow a justified departure.
- **Contextual choice:** choose using the stated conditions and verify the shared
  guarantees.

## Authority and decisions

- **Invariant:** require explicit current authority for each state change.
- **Invariant:** let the operator decline each independent choice separately.
- **Invariant:** disclose material unknowns before a dependent decision.

**Default:** reduce avoidable questions by planning through verification
and recovery before seeking a decision. Preserve all three guarantees and
the complete requested outcome even when this requires more decisions.

## Supported paths

**Invariant:** when designing, changing or assessing how a person or agent
achieves a goal, start from their role and actual or planned entry. Establish
the outcome and preserve required correctness, access controls, safety,
accessibility, informed choice and compatibility. Trace affected decisions
through their owners to direct and indirect consumers. Stop at an evidenced
unchanged boundary. State limits on visibility. Unknown consumers are not
an empty set. Defer only decisions that depend on material unknowns.

**Default:** make the supported path easier to find, predict and follow than
recreating it. Find why someone might bypass it. Let the owner enforce the
guarantee once. Remove repeated decisions and manual work without shifting
them to another role or phase. Retain necessary controls and alternatives.
Explain the cost and protected guarantee of a harder path.

**Contextual choice:** fit the mechanism and explanation to the goal and
authority. Preservation can suffice. For simplification claims compare like
conditions separately against the baseline and any plausible workaround.
Distinguish observed effort, predicted effects and evidence about people.
Report barriers outside scope separately.

## Change boundary and completion

Improve the touched responsibility and its causal effects proportionately.
Scope follows consequences across files and packages. Move to the intended
contract, update affected consumers and documentation, and remove superseded
forms. Preserve data and account for external effects and independent project
requirements. Completion joins the actual state, consumers, documentation,
and evidence, with remaining limits explicit. Evidence and sound decisions
take priority over context economy.
