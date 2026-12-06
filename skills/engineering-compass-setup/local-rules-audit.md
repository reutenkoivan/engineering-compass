# Audit project rules against Compass

Read every current project rule and every installed Compass rule. Start
with the root and scoped instructions, including overrides, and follow
their links to the project's canonical policy. Find other current policy
owners that apply to parts of the repository. Account for rules that are
written in configuration, schemas, or executable checks. Record each
requirement's source and effective scope.

Use the [Compass entry](../engineering-compass/SKILL.md) for effective project
precedence. Read the installed [principles](../engineering-compass/principles.md) for
the meaning of rule levels. Use the installed
[Context Map](../engineering-compass/context-map.md) to read every scope
entry and follow all category routes in full, including categories normally
read only conditionally. Read data that defines policy through its owning
category, including the UI pattern catalog through Design systems. Run the [complete command-graph audit](audit/commands-graph.md) and
[direct-dependency audit](audit/direct-dependencies.md) through their native owners.
Find current virtual packages and their effective owners and consumers, and
check that ordinary routes discover the applicable decisions.
The full traversal makes every owner available for comparison of project and
Compass policy. Bound each read to fit the available output. Recover any
truncated portion before counting that source as covered. When checking a
large policy data file in sections, verify complete coverage of the document.
Keep an audit checklist of expected sources and completed reads in the working
context. Finding a conflict does not close the traversal. Leave the audit
incomplete while any required source is inaccessible or incompletely read.

Read the installed [Workflow](../engineering-compass/workflow.md), including
its operator interface, request classifier and all indexed tasks. Follow Workflow’s links to its components, event rules, nested Design systems
workflow and all expert profiles. Use these instructions to
identify how the installed rules are applied and which findings need a comparison.
Audit project obligations against the governing rules and their scope.

Compare requirements, scope, levels, conditions, exceptions, and outcomes.
A conflict exists where two rules apply to the same situation and require
incompatible outcomes. Treat matching requirements, complementary policy,
and allowed departures from a Default as compatible. Use commands, CI,
schemas, and checks to verify the actual constraints. A check may enforce a
requirement even when the prose describes it elsewhere.

For each conflict identify the exact project and Compass sources, the
overlap, the incompatible outcomes, who is affected, and any mandatory
check the decision must satisfy. Track inaccessible or ambiguous rule
sources and obtain enough evidence to compare them before completing the
audit. For a legacy binding, distinguish project policy from the rules
supplied by its historical Compass source.
