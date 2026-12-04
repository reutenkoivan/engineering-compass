# Integration boundaries

## Planning: ownership and boundaries

**Invariant:** the consumer owns the capability it requires, its inputs/results,
and interaction guarantees. The adapter owns provider mechanics and translation;
composition owns construction, SDK configuration, and wiring. **Default:** reuse sufficient existing contracts;
introduce a seam for a real external-behavior, resource, translation, or supported
variation responsibility. Standard APIs may be used directly in their permitted
owner. Protocol types can be the meaningful interface of a protocol-owning module.
No wrapper per API, DI framework, `ports/` directory, or package per adapter is required.

Classify any code ownership, dependency direction, or composition affected by
an adapter seam. Identify resource ownership when the boundary acquires,
receives, or transfers a resource.
