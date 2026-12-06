# Diagnostics

**Invariant:** actionable information is a typed result/diagnostic. Passive observation
is synchronous and safe, never another result channel/retry owner/domain source.
Reporter, serialization, queue, transport or callback failures cannot affect outcomes
or throw/reject into callers. Delivery failures use dropped counts, separate state
or independent fallback without recursively reporting through the broken channel.
Observation need not deliver externally synchronously. **Default:** narrow event
owners define safe typed content; integrations transport it.
Universal logging/tracing/fallback needs its own justified responsibility.
