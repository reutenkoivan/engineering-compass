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

## Workflow composition

**Invariant:** classify each request by its requested result, affected
responsibilities and guarantees. Establish available facts autonomously before
asking about missing intent. Identify the requested endpoint and the actions
and prerequisites that lead to it. Keep causally linked outcomes in one workflow
and give independent outcomes separate paths. A question, routine status check
or other direct request can have a single local stage.

Read the stage registry in Product through the Context Map. Match each proposed
action to a stage by purpose, prerequisites and result. Use the most specific
applicable stage once at that position. Include shared actions inside the stage
when its procedure owns their transitions. Reach the procedure through the nearest
ancestor that can classify its responsibility, then follow its conditions for
transitions, verification and approvals. For an unmatched action, define its
result and how to check it locally. A stage completes when its result is
available and the applicable conditions for proceeding are satisfied. Stage
selection carries forward applicable prerequisites and the requested endpoint.

Classify every follow-up by its effect on the current outcome, decisions and
scope. Apply an operator's decision to the choice it resolves. Update the
basis affected by a clarification. When a new direction or finding changes a
stage result, return to the earliest affected stage and integrate the change
into the full current plan. Reuse valid results. Repeat verification, review
and approval when their basis changes, and reassess rule applicability before
dependent work. Continue independent authorized work.

Resolve a required prerequisite at the stage that owns it before starting
dependent review or work. If only the operator can settle a missing decision,
keep that stage active and ask for the decision in the current round.

In the next agreement round, compare with the last version shown to the
operator. Report changes to discussed decisions or their recorded consequences,
scenarios, guarantees, contracts, owners, transition conditions and verification
criteria. Report newly open decisions that gate the next stage and changes to
the validity of prior reviews or approvals. For each, show the previous and
current decision or condition and the action now needed. Keep the complete
current plan available for the agreement required by its procedure.

## Workflow guidance

**Invariant:** guide the operator through each agreed workflow that applies to
the task. Open every user-facing assistant message with a visually distinct
fenced `text` block. Use the G-02 left-to-right Git-style graph to show the
full path from its first stage to the agreed endpoint. Keep each applicable
documented stage visible as a distinct step. Label the path as proposed while
establishing its scope or endpoint. Use `↴` and `↳` to wrap long lines.

- `●` Completed stage. Include a short bracketed summary of the decision or
  result needed for later work.
- `◆` Active stage. Expand only the branch containing the action addressed in
  the message. Put one `HEAD` at the exact active position. Show completed
  actions, open decisions and alternatives relevant to the transition. Group
  similar internal steps if their distinction does not affect the next action.
  Include the full path of an agreed active nested workflow in that branch.
  Show other concurrent active stages compactly and identify them as concurrent.
- `○` Upcoming stage. Show only its name on the main path, in order. While a
  route is unresolved, show the common future path and put the alternatives and
  their conditions in the active branch. Check available facts and ask the
  operator to decide choices that determine the outcome. Once resolved, show
  the selected path.

On transition, collapse the completed stage to its summary and expand the
new active stage. When a stage change can proceed under existing authorization,
send a progress message with the updated graph before working in the new
stage. Then continue the authorized work. State the next action, who takes it,
and any operator input or approval the workflow requires. When blocked, place
the prerequisite or the action awaited at `HEAD`. On return, mark the affected
stage with `↶` and explain why. In the final message, mark the agreed endpoint
with `✓` once reached.

Two snapshots of a CSV export show autonomous preparation and the first
operator discussion after independent architecture review.

```text
● Business planning [CSV, implementation in scope] ── ● Business review [Fields and access approved] ↴

↳ ◆ Architecture planning ── ○ Architecture review ── ○ Cross-cutting review ↴
  ╰─ ◆ Evaluate export approaches (HEAD)
       ├─ Generate during the request
       └─ Prepare in the background and show readiness

↳ ○ Implementation ── ○ Change review
```

```text
● Business planning [CSV, implementation in scope] ── ● Business review [Fields and access approved] ↴

↳ ● Architecture planning [Background export, transition and proof planned] ↴

↳ ◆ Architecture review ── ○ Cross-cutting review ── ○ Implementation ── ○ Change review
  ╰─ ● Review by a separate AI ── ◆ Discuss the export approach with the operator (HEAD)
       └─ ○ Approve current reviewed plan
```

## Classification closure

1. Start at Context Map. Classify the requested outcome and its known causal
   consequences to establish the workflow and endpoint. Select rules for the
   current action at the active stage. Keep upcoming stages at the level of
   their names and transition conditions until their rules are needed.
2. Before opening a child rule file, identify the current decision, action or
   check that needs it and the known fact that matches its parent's condition.
   Finish reading the parent in a tool call before selecting its child. Open
   selected children in a later call, using the parent's conditions. Before
   each read, including each file in a batch, reuse complete current text
   already available in context. Read newly selected files completely,
   including their exceptions. When the request concerns an
   established fact, use the narrowest canonical source and finish when it
   supplies the answer.
   The current stage's completion criteria determine when its result is ready.
   A lookup of a stage's completion rule ends with that fact. Performing the
   stage activates its procedure. Classify consequences separately if the fact
   reveals a new responsibility.
3. When a condition is unresolved and could change the current action or its
   prerequisites, establish it before dependent work. Return to the nearest
   ancestor that can classify a new fact, operator decision or stage transition.
   Load newly applicable rules before work that depends on them. Reuse complete,
   unchanged reads still available in context. Continue independent authorized
   work and revise the affected plan and proof before resuming dependent work.
4. For an explicit full Setup audit, use the audit scope to traverse every
   branch, including conditional rules and the policy data they own.

An attempted read with truncated output is not complete; recover the missing
portions of required material before dependent work, reusing unchanged portions
that remain available in context.

If facts are known but routing still cannot classify the responsibility, make
the routing gap explicit and resolve whether it needs a rule or remains a local
choice. Loading every domain or borrowing the nearest domain is not closure.
Apply rules within their documented scope. A relationship or fact reference
can prompt investigation of applicability.

Start with canonical behavior, code, configuration, and evidence owners. Read a
small relevant Scenario whole. Follow consumers, prerequisites, neighboring
outcomes, shared resources, and affected evidence, including semantic
dependencies without explicit links. Use ID search and native collection or
reporting when needed. Reuse unchanged complete material while it remains
available and current in context, unless current instructions require rereading.

If the foundation, Context Map, or an applicable rule file is unavailable,
identify its exact path, cause, and dependent work. Pause that work, restore a
proven reference or agreed source, and resume classification. Continue independent
work and report any outstanding recovery.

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
