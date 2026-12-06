# Scenarios and Checks

**Contract specification** means stating what the responsible owner accepts,
guarantees, and constrains. It is an activity, not a mandatory new document.
Exact schemas, interfaces, and configurations keep their canonical owners.
A Scenario models behavioral paths; a Check identifies a guarantee in documented
context; a test supplies executable evidence. Use authored Markdown and IDs;
there is no required SOM, JSON projection, generated evidence index, or registry.

## Planning: the behavior model

**Invariant:** one Scenario has one independent external Stimulus and a finite
acyclic tree of behaviorally meaningful States and Transitions. Preserve the
main successful route and early terminal outcomes. Include the Scenario boundary,
outcome perspective, Initial State, primary successful Terminal State, stimulus
initiator/event/symbolic inputs, prerequisites and references to external
guarantees, state facts, transition events/guards/targets, and terminal outcomes.

**Default:** one complete Scenario lives at its narrowest stable behavioral
owner in `docs/scenarios/<scenario-id>.md`. Composition can be that owner, including
the repository root. A root catalog may link to local definitions. Test splitting
does not require mirrored MD splitting. A State or Check ID alone is not a reason
for another file; justify a departure on the concrete large Scenario before
splitting its documentation.

**Invariant:** each category has one canonical definition in the repository.
Multiple references or test files do not create more definitions. A Scenario root
is a navigation category, not a runtime State. Initial State begins its behavioral
tree; prerequisite references to other Scenarios are not parent edges.

### Markdown grammar

**Default:** use these definitions; names following the ID are human-readable:

```markdown
# Scenario [[scenario-id]] — Name
## Scenario boundary
- **Outcome perspective:** ...
- **Initial state:** [[scenario-id/initial-state]].
- **Primary terminal:** [[scenario-id/success-state]].
## Stimulus
- **Initiator:** ...
- **Trigger:** ...
- **Inputs:** ...
## Preconditions
- A required fact, or a reference to its owner.
## State [[scenario-id/initial-state]] — Name
- **Holds:** ...
- **On:** an event
  - **Primary:**
    - **When:** a condition
    - **To:** [[scenario-id/success-state]].
### Check [[scenario-id/initial-state#check-id]] — Name
- **Guarantee:** the guarantee or its precise canonical reference.
- **Paths:**
  - **Entry:** [[scenario-id/initial-state]].
    **Target:** [[scenario-id/success-state]].
## State [[scenario-id/success-state]] — Name
- **Holds:** ...
- **Kind:** successful.
- **Outcome:** ...
```

This is a syntax illustration, not a complete product specification. Fill only
concepts that exist; omit empty inputs, conditions, or lists. `On completion`
represents a transition without a separate event. A root-owned Check uses
`## Check [[scenario-id#check-id]] — Name`; a State-owned Check uses the third-level
heading shown above. Other `[[full-id]]` uses are references. Do not add a second
ID field or HTML anchor merely for ID navigation.

**Default:** present States as flat sections.
**Invariant:** heading order and indentation do not define ancestry.
`Initial state` connects the Scenario category to its initial
State. `To` is the sole authored source of behavioral edges. Every State is
defined once and reachable; each after Initial has one parent; there are no
cycles. The same parent can reach the same child through different events or
guards. Guards are mutually exclusive and cover known outcomes within a single
`On`, not across independent events. `Primary terminal` and `Primary`/`Terminal`
mark the successful route and early outcomes. Terminal States own their `Holds`,
`Kind`, and `Outcome`, have no outgoing edges, and are not redefined inside `To`.
Avoid a parallel `Parent` field or separately authored tree.


Read [Checks](checks.md) for guarantee meaning, scope and identity.
