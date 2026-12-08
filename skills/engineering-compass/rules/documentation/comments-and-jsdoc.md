# Code comments and JSDoc

## Comments and JSDoc

**Invariant:** code/types express what; narrative comments explain purpose,
ownership, invariants or non-obvious consequences without a documentation quota. **Default:** function JSDoc records non-obvious whole-function rationale
at its stable owner, not mere public visibility. **Invariant:** branch/expression/
workaround rationale stays adjacent.
Preserve contract tags and type-bearing JS JSDoc without repeating TS parameters/
returns. **Default:** preserve the decision driver, choice and consequence in narrative comments where needed
and remove stale rationale. Deprecation
text does not authorize compatibility code.

When working on code comments, apply the [Code extraction invariant](../code.md)
including for a comment-only edit. Treat any type or code
contract that a comment or JSDoc defines or changes as an affected code
responsibility.

When a non-obvious simplification holds only within a material limit, record
the reason and observable condition for reassessment beside the choice.
For example, when an owner caps input at 8 MiB, reading it into memory can
be reasonable under the measured concurrency budget. Reassess peak memory
before raising the cap or allowed concurrency. When the owning code and
source already explain the rationale and condition, use those directly.
