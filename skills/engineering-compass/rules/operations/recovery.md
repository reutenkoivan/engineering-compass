# Recovery

**Invariant:** establish the path a risky release actually relies on. Identify
the trigger, target version or state, affected resources, candidate writes and
external effects. For rollback, rehearse in a suitable environment and observe
critical behavior and signals after restoring the target. Measure elapsed
time against the agreed recovery limit. For snapshot-based recovery, establish
the permitted and observed boundary of loss since capture.

If rollback is unavailable, evaluate the chosen fallback against the agreed
restoration time or the limits, affected scope and timing of containment. Observe the actual return of the
critical behavior or the bounded impact, including the relevant state at
resource and effect owners. Late recovery, excess impact and unknown state
leave the corresponding proof open. The release owner decides whether the
established result satisfies its condition.
