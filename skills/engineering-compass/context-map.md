# Engineering Compass Context Map

## Navigate the rule tree

1. Read this map in full. Choose an owner whose condition matches the
   current question, action or known consequence.
2. At each level, check which selected entries are already available in full
   for the current executor. Reuse that text, including when a new consequence
   adds a sibling branch. Batch only missing or stale selected entries and
   wait for their complete output.
3. From each complete entry, choose only the children whose conditions are
   met. Apply step 2 to those children in a later call. An already-read owner
   stays out of the child read batch. Stop a branch when no child applies.

An explicit Setup audit traverses the entire tree.

## Rule entry points

| Rule owner | Read the complete entry when the task or its consequences involve | Insufficient by itself |
| --- | --- | --- |
| [Code](rules/code.md) | Module and interface boundaries, file exports or exported entity changes, decomposition, dependency direction, frontend file structure or framework entry delegation, value/state/resource ownership, validation, failure and async semantics, retry, diagnostics, groups and ordering, effect confirmation, names in code or authored protocols and persistence, dependency choice, algorithms, or performance. Includes code-comment edits for the extraction rule and types or contracts affected through JSDoc. | A spelling-only correction outside exported entities, reading unchanged implementation, or running an unchanged command. |
| [Terminology](rules/terminology.md) | Choosing or changing a semantic name or term across code, authored contracts, persistent names or substantive documentation and explanations. | Unchanged accepted terminology or spelling-only work. |
| [Refactoring](rules/refactoring.md) | Planning, carrying out, or reviewing structural changes in implementation, tests, tooling, or documentation that preserve identified guarantees or meaning. | Formatting, mechanical import sorting, or a spelling correction alone. |
| [Documentation](rules/documentation.md) | Comments or JSDoc, repository documentation, semantic terms or titles in prose, documentation ownership or lifecycle, or substantive design/contract explanations (including in conversation). | A spelling correction without semantic change or an ordinary status update/summary of established facts alone. |
| [Product](rules/product.md) | Product stage prerequisites, review, approval or validity, including questions about completing Architecture review. Also covers inputs, outcomes, transitions, invariants or supported product guarantees, including those expressed in types, JSDoc or internal tools. Include material revisions and reviews of these guarantees. | A mechanical change preserving established meaning or an ordinary status lookup. The current subject still determines what rules apply. |
| [Behavior](rules/behavior.md) | An identified canonical Scenario or Check to define, change, restore, evaluate, or reconcile with implementation or evidence in the current work. This includes an independent Check and reconciliation when Test files stay the same. | A plan that changes mechanisms, lifecycle, external effects or planned proof while retaining the canonical model. Route those design decisions through their own owners. |
| [Testing](rules/testing.md) | Evidence design, implementation, evaluation, or maintenance, including changes to the guarantees, Scenarios, supported environments, or execution that existing evidence must cover. Test data, declarations, and support also qualify, including Stories and rendering support with no change to proof. | Running existing tests or reading an unchanged test only to establish a contract fact. |
| [UI](rules/ui.md) | Design-system setup or changes, or using or evaluating shared visual decisions in UI, documentation, research or planning. Also covers presentation meaning, composition or styling, view state, action availability, interactions, accessibility, semantic view interfaces, or customization. | A UI consumer of a headless module, frontend file placement with established unchanged UI responsibilities, a mechanical view import correction, or testing unchanged UI behavior. |
| [Integrations](rules/integrations.md) | Interaction across a contract owned elsewhere, including in-process boundaries. Covers configuration, translation, effects, resources, and lifecycle, including work with real external resources and uncertain outcomes of attempted external effects. | Mention of HTTP, pure stub data, unchanged native tool I/O, or reading an unchanged adapter. |
| [Tooling](rules/tooling.md) | Configuration, commands, task graph, discovery and inputs, toolchain, dependency manifests, CI and hooks, builds, entry mapping, delivered documentation or examples, publication intent, versions, channels, compatibility, or delivery artifacts. File and package additions, moves, renames, and removals qualify for affected tool selection. | Running an unchanged command; a CLI/compiler product feature without such consequences. |
| [Operations](rules/operations.md) | Proof of recovery or containment that a risky release relies on, actionable alert delivery, or aggregate operational metrics and series budgets. | Recovery unrelated to a release decision, or an individual diagnostic event without an operational alert or aggregate metric consequence. |
