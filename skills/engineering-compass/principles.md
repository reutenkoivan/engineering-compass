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

## Change boundary and completion

Improve the touched responsibility and its causal effects proportionately.
Scope follows consequences across files and packages. Move to the intended
contract, update affected consumers and documentation, and remove superseded
forms. Preserve data and account for external effects and independent project
requirements. Completion joins the actual state, consumers, documentation,
and evidence, with remaining limits explicit. Evidence and sound decisions
take priority over context economy.
