# State preparation

**Contextual choice:** prepare materialized state by the shortest production path
and confirm prerequisites; internally traversed state uses normal invocation and a
Test-interpreted witness. **Default:** replay preceding transitions only when production
preparation cannot establish state. **Invariant:** use production access without private
writes/testing handles. `At` invents no entry; `Paths` proof accounts for Entry, Target,
guards, events and temporal property, not just final success. Targets may be intermediate
without pausing production or adding handles; missing witnesses are evidence gaps.

For a migration that changes existing state, use representative records from
the old schema and rehearse the actual ordered transition, including required
post-migration work and supported interruption or repetition. Read the results
through the supported interface. For example, verify that a previously finished
export remains available until its original deadline, that an expired export is
rejected, and that an unfinished export follows its supported outcome. Check
these separately from a new successful export.
