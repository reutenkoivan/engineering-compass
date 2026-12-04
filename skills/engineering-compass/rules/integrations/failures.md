# Integration failure meaning

When classifying provider failures or mapping outcomes, identify affected
operation semantics, including validation, expected negatives, defect channels,
and the handling of public results and raw causes.

An SDK throwing does not determine the category. **Default:** recognize known
failures around the relevant external operation, not with a blanket catch that
disguises pipeline defects as missing/unavailable. Unknown causes remain unknown.
Public results contain safe contractual information. Keep raw provider payloads
out of public and telemetry payloads. Evidence must also distinguish a mapper
defect from an expected provider failure.
