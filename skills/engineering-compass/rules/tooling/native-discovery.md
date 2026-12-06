# Native discovery

**Invariant:** tool-selected inputs match policy/configuration. Workspace, typecheck,
tests, entries and packaging are distinct sets; coordinate without parallel manual
indexes. Broad globs can hide invalid placement; narrow ones can omit required files.
Layout enforcement differs from native discovery. **Default:** use native includes/
excludes/entries; canonical explicit public-entry lists do not automatically become globs.

File/package additions, moves, renames and removals require affected-selector, consumer,
stale-reference and unwanted-output checks. Generated status/`.gitignore` does not define
every input set. Ordinary content edits need no all-config reread. Collection proves
declarations/selection, not behavior/artifact validity; counts do not establish the set.
