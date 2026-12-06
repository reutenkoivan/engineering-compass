# Cases

**Invariant:** extract Scenario Cases from executable Test files. Cases hold immutable
semantic input, controlled dependency outcomes and optional independent expected values, not setup,
subject creation, lifecycle, actions, observations, proof or copied tree prose. Titles
own Check references; MD owns `At`/`Paths`. With multiple paths, case name/data plus
preparation/action identifies the path. **Default:** no `Case.path`, scenario/Entry/Target
metadata, framework or JSON is required. One Case may serve several Checks. Keep small
coherent sets in adjacent `cases.ts`; split by responsibility into `<behavior>.cases.ts`.
Scenario-shared support belongs in `internal`; independent data keeps its own owner.
Use files when bytes/format/layout matter, otherwise authored TS/JS. Name data directories
by meaning; do not mix resources into a generic fixture collection.
**Invariant:** executions cannot mutate shared Cases, including nested data. Allocate
mutable buffers/handles/stub state per execution. `readonly` does not prove isolation;
ownership can suffice without universal copying/freezing.
