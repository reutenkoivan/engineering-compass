# Integration diagnostics

When defining or changing diagnostic delivery or retry events, classify
actionable results, passive observer isolation, diagnostic failure handling,
retry event semantics, and safe typed content.

A contractual receipt or write is not passive merely because it is named
a log. When projecting retry events, keep budget end separate from the
confirmed effect. An unknown result is open for reconciliation of that
attempt and does not increment confirmed failures. Use the effect owner's
confirmed result once. A user-facing delay can cross its own alert threshold. **Default:** use sufficient
existing facilities for transport, with the narrow event owner defining content.
No raw duplicate logging or obligatory logging/queue framework follows.
