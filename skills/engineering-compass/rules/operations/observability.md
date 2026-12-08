# Observability

## Actionable alerts

**Default:** page for a sustained user symptom or predictable material impact
that calls for immediate action. Set the scope, threshold, duration, intended
receiver and delivery window. Define the behavior for sparse or missing data
when it changes the decision. Give the receiver the first check and escalation
path. Observe a test crossing the threshold reach the receiver in time. Use a
short spike, blocked route and late delivery to distinguish threshold behavior
from timely receipt. Exercise escalation without acknowledgement if promised.

A late export can cross a symptom threshold while the effect is still unknown.
Track the symptom separately from the confirmed failure count and from any
separately configured unknown-state signal.

## Aggregate metrics

**Default:** keep metric dimensions bounded and useful for the required
operating questions. Agree the series budget, time window and owner. Prefer
dimensions such as a route template, status class or known provider. Use request
identifiers for correlation in logs or traces. Observe a distribution when
tail latency matters.

Exercise varied traffic and unexpected dimension values. At the metrics store,
verify the number of series in the agreed window and that needed queries still
work after grouping, dropping or rejecting values. State the effect of the
selected policy on the operating question.
