# Test resources

**Default:** keep simple inputs/dependencies local; fixtures need a lifecycle, isolation,
readiness or boundary responsibility. Use native runner adapters for injection/scope/order/
cleanup; resources stay runner-independent. Construct subjects explicitly in Tests or
composers, not hidden in fixtures. **Invariant:** own completion from creation, including
partial setup and Test failure; borrowing transfers no ownership. **Contextual choice:**
broader resource scope needs per-Test isolation or concurrency-safe restoration;
clearing shared namespaces after Tests does not isolate concurrent executions.
**Default:** keep support near its Scenario/`internal`; independent environment resources
may use `test/fixtures/<role>-fixture.ts`. No fixture framework or automatic support-file
test suite. Roles: Stub controls, Spy records, composer wires, Driver performs a real multistep
action, Probe/witness observes, Page Object exposes interaction, renderer/bootstrap
establishes environment. Support owns no expectations or pass/fail. Native `mock` APIs
are allowed with explicit roles; an ambiguous Mock is not a responsibility. Prefer
direct actions/native observations over proof-hiding `runScenario`. External test kits
need an accepted support contract; exporting a helper does not make it public automatically.
