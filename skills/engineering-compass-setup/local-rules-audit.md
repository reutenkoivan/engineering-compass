# Audit project rules against Compass

Read every current project rule and every installed Compass rule. Start
with the root and scoped instructions, including overrides, and follow
their links to the project's canonical policy. Find other current policy
owners that apply to parts of the repository. Account for rules that are
written in configuration, schemas, or executable checks. Record each
requirement's source and effective scope.

Read the installed [principles](../engineering-compass/principles.md) for
the meaning of rule levels. Use the installed
[Context Map](../engineering-compass/context-map.md) to read every scope
entry and follow all category routes in full, including categories normally
read only conditionally. Read data that defines policy through its owning
category, including the UI pattern catalog through Design systems. Follow
the complete command-graph and direct-dependency audits reached through Tooling.
The full traversal loads all owners together for comparison of project and
Compass policy.

Read the installed [Workflow](../engineering-compass/workflow.md), including
its operator interface, request classifier and all indexed tasks. Follow the
classifier's links to all three expert profiles. Use these instructions to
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
