# Workflow

Read [Request classification](workflow/classifiers/request.md) for decisions
about the current request, new evidence, or a returned task result. Complete
this read in its own tool call before opening UI, a task or an expert profile.
Use the chosen route and inputs to perform the handoff.

When classification selects a component, read the
[operator interface](workflow/ui.md) before its first use. Reuse current
text already available. Supply the route, state and relevant evidence in
the first message that can render the component. If a progress graph is
ready, show it before continuing the selected work. Use plain text for a
route that selects no component and reassess presentation when the route
or evidence changes.

1. Batch already selected independent files in one tool call when their
   full text fits. Each selection must stand on what is already known.
   Complete each owner's read before selecting its children. Reuse current
   text and recover truncated reads before dependent work.
2. For a local action, perform the selected task. For a delegated action, pass
   the prepared inputs, task instructions, applicable rules or their verified
   sources, and capability limits to the selected executor. Start a separate
   agent with only the selected context when the route requires isolation.
   Give each dispatch an identity and record its executor, subject, and input
   revisions in the working context. If a requested tool or executor is
   unavailable, return that fact to classification.
3. Return the result or interruption with its dispatch identity, subject,
   revision, source and unresolved limitations. Pass operator replies and
   external confirmations as events. Keep the current work and waiting
   conditions identifiable in existing records or context.

## Task index

Use each link to read the complete task contract when its result is needed for
the current action or is itself the subject of a question.

| Result | Task |
| --- | --- |
| Current working facts and open prerequisites | [Establish working basis](workflow/tasks/establish-working-basis.md) |
| Comparison or a fact that distinguishes options | [Investigate and compare options](workflow/tasks/investigate-and-compare-options.md) |
| Change or preservation plan | [Prepare or revise change plan](workflow/tasks/prepare-or-revise-change-plan.md) |
| Independent findings when an eligible reviewer can take the current subject | [Conduct independent review](workflow/tasks/conduct-independent-review.md) |
| Transferable review packet, including while a reviewer is unavailable | [Prepare review packet](workflow/tasks/prepare-review-packet.md) |
| Request for an operator decision on a specific subject | [Request operator decision](workflow/tasks/request-operator-decision.md) |
| Current evidence for a candidate or outcome | [Verify actual result](workflow/tasks/verify-actual-result.md) |
| Confirmed conditional publication or transition | [Publish or transition under a condition](workflow/tasks/publish-or-transition-under-a-condition.md) |
| Current business basis | [Establish business basis](workflow/tasks/establish-business-basis.md) |
| Complete architecture plan | [Prepare architecture plan](workflow/tasks/prepare-architecture-plan.md) |
| Independent assessment of guarantee coverage | [Assess guarantee coverage](workflow/tasks/assess-guarantee-coverage.md) |
| Candidate against an approved basis | [Implement approved change](workflow/tasks/implement-approved-change.md) |
| Reviewed changes, current evidence and limitations | [Review change](workflow/tasks/review-change.md) |
