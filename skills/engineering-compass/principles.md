# Principles

These principles guide work that uses Engineering Compass.

## Philosophy

Reduce cognitive load across planning, implementation, business reasoning,
analysis, documentation, and other solution text. Make it easier to locate a
responsibility, understand its behavior, and trace the consequences of a change.

The file tree is a navigation interface. A developer commonly understands a
module directory as an encapsulated responsibility. Names and placement should
help identify which files answer a problem, while keeping relationships to
other responsibilities visible. A directory used for classification or data
does not become a module merely because it is a directory.

A module creates a mental abstraction for a coherent problem. Its purpose is
responsibility, not a minimum reuse count. Consistent decisions under the same
conditions let people transfer understanding between parts of the solution.

Cognitive convenience must preserve performance and reliability. Evaluate
algorithms, data structures, passes, memory, execution, and failure consequences
alongside readability. Claims about runtime properties need appropriate
evidence. Reliability does not reinstate an obsolete contract during an agreed
change to its replacement.

Where applicable rules leave a choice undefined, establish the facts, purpose,
responsibility, and existing requirements; identify the undecided part; choose
a local solution using these motives; verify its consequences. Explain material
trade-offs briefly. This creates neither a new skill invariant nor a requirement
to approve every local choice. Missing product intent or conflicting requirements
needs resolution; philosophy supplies neither missing facts nor permission to
ignore an applicable rule.

## General principles

Use these in both planning and implementation:

| Principle | Planning | Implementation |
| --- | --- | --- |
| Start with meaning and responsibility | Identify the problem, intended contract, and affected owner. | Judge structure by the responsibility it expresses. |
| Decompose by coherent responsibilities | Establish parts, boundaries, owners, and their combined result. | Keep related meaning together; revise boundaries when responsibility changes. |
| Make direction explicit | Distinguish dependency direction, the route to understanding, and execution prerequisites. | Preserve the intended dependencies and explanation order; express required sequencing and independent work. |
| Keep knowledge with its owner | Find canonical sources of facts, decisions and guarantees. | Reuse guarantees and decisions from their canonical owner. When ownership moves, update the consumers and references that depend on it. |
| Justify complexity | Name the concrete need and obligations of an abstraction, dependency, or mechanism. | Retain sufficient solutions whose obligations are justified. |
| Make meaning and reasons legible | Establish what each concept means, agree on its term and identify material constraints. | Express meaning through names and structure, and use the agreed terms across representations. Explain non-obvious decisions at their owner. |
| Prove the required property | Identify the claim and sufficient evidence. | Verify that property and state the evidence's limits. |
| Complete the consequences | Identify consumers and dependent materials. | Finish the causal transition and remove superseded parts. |

**Invariant:** in semantic naming and explanations, use one term per concept.
Names express accepted responsibility and scope, including justified qualifiers.
Establish that scope from the accepted contract. **Default:** preserve external
vocabulary and make its mapping explicit where it differs from the agreed terms.

For a non-obvious decision, explain what drove it, what was chosen, and what follows
from that choice.

A readable explanation need not imply sequential execution. Data flow does not
determine import direction. These principles prescribe no universal layer stack,
file layout, API, test syntax, or document format.

## Normative meaning

Determine applicability and follow the project precedence defined at the
Compass entry before applying these levels.

- **Invariant:** holds whenever its scope applies.
- **Default:** the normal choice. A departure identifies the concrete case and
  preserves the rationale; a checker must not reject a justified departure.
- **Contextual choice:** choose using the stated conditions and verify the shared
  guarantees rather than treating one option as mandatory.

Keep each rule's scope, level, requirement, rationale, conditions, exceptions,
and evidence together at one normative owner. Planning and implementation refer
to that rule rather than declaring it twice. Explicit Setup is the procedure
for auditing and reconciling conflicts with project policy.

## Change boundary and completion

Apply the Boy Scout rule to the task and its consequences: bring the touched
integration responsibility as close as practical to the applicable rules' target
design. Improve existing code in that responsibility as needed. Physical
adjacency alone does not expand the scope, and the scope can cross files or
packages when consequences do.

Move to the intended contract, update affected consumers, and remove replaced
forms instead of maintaining backward compatibility. Preserve data and account
for external consequences; independent project requirements cannot be silently
changed. Completion means the responsibility, consumers, documentation, and
evidence agree, superseded parts are removed, and remaining limitations are
explicit. A plan for an external action is not evidence that it happened.

Context economy is subordinate to sufficient decisions and evidence.
