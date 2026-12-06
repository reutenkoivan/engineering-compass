# Audit the command graph

During a full Setup audit, audit the **whole repository
task graph**: root/package commands, runner configuration, hooks, CI and implicit
invocation dependencies. Compare every edge with command policy; show current/recommended
structure, missing/unnecessary/inconsistent prerequisites and concrete reasons. This
differs from the direct-dependency audit. Later tasks inspect causal changes, not the
whole graph by ritual.
