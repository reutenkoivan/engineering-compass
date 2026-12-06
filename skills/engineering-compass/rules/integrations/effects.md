# External effects

## Confirmation, cancellation, and writes

**Invariant:** define the promised effect, when it takes force, and sufficient
confirmation, including promised visibility/durability. Promise settlement, queue
acceptance, and confirmed state change differ unless the contract equates them.
Classify cancellation, supersession, commit, and reconciliation semantics
when an external effect can be attempted. Abort or timeout after a remote request does not prove that
the effect stopped. Reconcile unknown outcomes through the owning contract; readback
must distinguish this operation, since a newer revision may belong to another
writer. Confirmation does not erase cleanup/resource obligations. No universal
status endpoint, timeout, or physical interruption mechanism is required.

When promising atomic state or dealing with concurrent writers, classify
staging, commit, and conflict semantics.
For concurrent external writers the provider must enforce the base revision or
precondition atomically with the write at its owning boundary. The adapter must pass the
required condition and distinguish the resulting owned state, conflict and
unknown effect. Read-then-unconditional-write is insufficient.
Continuation after conflict must be supported by the contract and reevaluate
the original intent. Do not invent merge behavior. Sequential external actions
do not become one transaction; compensation/rollback needs its own actual contract.
