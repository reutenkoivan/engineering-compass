# Code comments and JSDoc

## Comments and JSDoc

**Invariant:** code/types express what; narrative comments explain purpose,
ownership, invariants or non-obvious consequences without a documentation quota. **Default:** function JSDoc records non-obvious whole-function rationale
at its stable owner, not mere public visibility. **Invariant:** branch/expression/
workaround rationale stays adjacent.
Preserve contract tags and type-bearing JS JSDoc without repeating TS parameters/
returns. **Default:** apply the rationale principle to narrative comments
and remove stale rationale. Deprecation
text does not authorize compatibility code.

When working on code comments, include function extraction for comments in the
classification, including in a comment-only edit. Treat any type or code
contract that a comment or JSDoc defines or changes as an affected code
responsibility.
