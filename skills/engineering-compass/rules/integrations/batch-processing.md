# External batch processing

Classify atomic or reporting guarantees, per-input outcome accounting,
prerequisites, scheduling, settlements, defects, and result order when
processing multiple external inputs.

Decide the group guarantee before execution. **Invariant:** each correlated
final outcome retains confirmed effects, failure meaning, and uncertainty.
Repeats do not multiply final outcomes. Do not retry confirmed successes because
siblings fail. Compensation has its own accepted effect, conditions, and
failures. An unconfirmed shared commit stays unknown. No automatic rollback,
saga, or resumption API follows.

A shared limit must cover its promised scope across callers. Per-instance
limits do not prove a process-wide limit. Prefer sufficient existing
provider/client mechanisms. Settlement accounting promises neither infinite
waiting nor physical cancellation. Verify varying completion order, failures,
and the actual resource-limit scope.
