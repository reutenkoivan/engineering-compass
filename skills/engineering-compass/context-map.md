# Engineering Compass Context Map

For every Compass request, read the workflow stage registry in Product.
Use the affected responsibilities to plan the route. Apply Classification
closure to select areas and categories by the current action and known
conditions. Read each selected owner in full and follow matching child links.
Each link descends from the node that classifies it to the relevant rule owner.
An explicit full Setup audit uses its full audit scope for selection.

## Rule entry points

| Rule owner | Read the complete entry when the task or its consequences involve | Insufficient by itself |
| --- | --- | --- |
| [Code](rules/code.md) | Module and interface boundaries, file exports or exported entity changes, decomposition, dependency direction, frontend file structure or framework entry delegation, value/state/resource ownership, validation, failure and async semantics, retry, effect confirmation, names in code or authored protocols and persistence, dependency choice, algorithms, or performance. Includes code-comment edits for the extraction rule and types or contracts affected through JSDoc. | A spelling-only correction outside exported entities, reading unchanged implementation, or running an unchanged command. |
| [Refactoring](rules/refactoring.md) | Planning, carrying out, or reviewing structural changes in implementation, tests, tooling, or documentation that preserve identified guarantees or meaning. | Formatting, mechanical import sorting, or a spelling correction alone. |
| [Documentation](rules/documentation.md) | Comments or JSDoc, repository documentation, semantic terms or titles in prose, documentation ownership or lifecycle, or substantive design/contract explanations (including in conversation). | A spelling correction without semantic change or an ordinary status update/summary of established facts alone. |
| [Product](rules/product.md) | Every request for stage selection. Select the request process and its applicable stages for semantic work on inputs, outcomes, transitions, invariants, or supported guarantees, including guarantees expressed through types, JSDoc, or internal tools. | A mechanical import move or a fact lookup selects only the registry and any matching shared stages unless another condition applies. Read a stage as a source when establishing a fact about it. |
| [Behavior](rules/behavior.md) | Defining, changing, restoring, or evaluating a behavior model: states, transitions, Check meaning/IDs, ancestry, or model agreement with implementation and affected evidence. Reconciliation can apply even when Test files stay the same. | Markdown format, moving a link, or changing a fixture without changing model meaning. |
| [Testing](rules/testing.md) | Evidence design, implementation, evaluation, or maintenance, including changes to the guarantees, Scenarios, supported environments, or execution that existing evidence must cover. Test data, declarations, and support also qualify, including Stories and rendering support with no change to proof. | Running existing tests or reading an unchanged test only to establish a contract fact. |
| [UI](rules/ui.md) | Design-system setup or changes, presentation meaning, composition or styling, view state, action availability, interactions, accessibility, semantic view interfaces, or customization. | A UI consumer of a headless module, frontend file placement with established unchanged UI responsibilities, a mechanical view import correction, or testing unchanged UI behavior. |
| [Integrations](rules/integrations.md) | Interaction across a contract owned elsewhere, including in-process boundaries. Covers configuration, translation, effects, resources, and lifecycle, including work with real external resources and uncertain outcomes of attempted external effects. | Mention of HTTP, pure stub data, unchanged native tool I/O, or reading an unchanged adapter. |
| [Tooling](rules/tooling.md) | Configuration, commands, task graph, discovery and inputs, toolchain, dependency manifests, CI and hooks, builds, entry mapping, or delivery artifacts. File and package additions, moves, renames, and removals qualify for affected tool selection. | Running an unchanged command; a CLI/compiler product feature without such consequences. |
