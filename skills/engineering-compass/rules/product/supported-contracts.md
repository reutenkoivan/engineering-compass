# Product supported contracts

## Supported contracts

**Invariant:** identify consumers and the boundary providing a supported
capability. Publication and human users do not define it: a private workspace
package can support other packages. Local exports are not automatically public;
actual external usage and accidental exposure need investigation. Distinguish
current, concretely planned and illustrative consumers. Planned capability may
have zero current consumers; exposure still needs justification.

**Default:** provide a sufficient focused main entry for actual or planned common
uses. Independent supported capabilities may have their own entries; no package
root, entry depth or all-leaf re-export quota follows.

**Invariant:** for each affected channel, trace the role's goal from its
available entry and permissions. Determine how the consumer can recognize
the outcome or uncertainty and find the next permitted action, if any,
without private knowledge or coaching. Include alternatives, limits and
recovery. Use verified command syntax for operational guidance. Label
proposed syntax explicitly or omit it when unspecified.
A command can expose the supported status lookup with the original
attempt identifier. When reconciliation is unavailable or unauthorized,
report the recovery gap and its consequence for readiness, even in drafts.
Describing uncertainty correctly can complete an analysis. It leaves the
capability that depends on confirmation unverified. Keep independent
capabilities available.

While an effect is pending or unknown, each operation owner must enforce
its preconditions through every entry, including protection against unsafe
repetition and premature dependent actions. Verify authority before acting.

**Invariant:** before dependent implementation, present the exact affected
access/interface, capability scope, inputs/results, invariants, order, failures
and lifecycle where relevant. Show current and target forms, direction,
consumers, transition and proof. Opening a supported boundary explains why
private implementation is insufficient. Assess independent contract dimensions:
imports/access/exports; TypeScript inference/declarations; runtime inputs,
results and behavior; wire/persisted values; canonical bytes/identity; and
generated/delivered artifacts. Relevant dimensions require sufficient evidence,
not a compulsory per-edit table or declaration-test suite. Classify effects on
the evidence for changed guarantees, including existing evidence that must cover
changed types, formats, or compatibility claims.

For migrations identify usage/data, accessible changes, unknown consequences and
transition conditions. No local reference is not proof of no external consumer.
An open audience uses supported patterns and explicit verification limits rather
than an invented exhaustive census. Move accessible consumers to the target and
remove superseded forms. For work outside access, identify action, owner, order
and confirmation. Data migration can replace an old contract; removing
compatibility does not permit data loss or changing already issued meanings.

Completion requires accepted guarantees, actual accessible surface,
implementation, causal consumers and sufficient evidence to agree. Distinguish
local completion, a prepared external plan and confirmed full transition; expose
material unknowns and outstanding prerequisites.
