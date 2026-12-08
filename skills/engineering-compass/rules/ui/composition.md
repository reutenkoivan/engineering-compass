# UI responsibility and composition

## Planning: responsibility and composition

**Invariant:** a narrow composition owner binds application resources, owns its
semantic UI state and created requests/subscriptions, and prepares a coherent
snapshot of template inputs. A controlled template renders that explicit interface
and invokes supplied semantic actions. It does not obtain hidden application
store/router/network/global state. Domain rules retain one canonical owner; UI
does not duplicate them to derive availability or presentation. Borrowed resources
retain their completion owner. Published snapshot values do not mutate covertly;
new state may yield a new snapshot, without mandatory memoization, deep freeze, or
forever object identity.

A simple already-controlled part with no orchestration responsibility needs no
empty controller/resource layer. No centralized app controller, class, custom
store, or file-count scaffold is required.

**Invariant:** child views receive narrow readonly inputs and semantic actions
for their responsibility, not the entire store/controller/parent props for
convenience. Type size alone does not define a violation. Normalize browser,
form, route, or native inputs at the platform-facing boundary; merely renaming
an event does not make it semantic. Handling DOM events inside a view is valid:
extract needed values, invoke the semantic action, and use canonical validation.
Callback sync/async behavior and return types follow the action's contract,
which may specify a result other than `void`. Classify any affected operation mode.

Include live platform handles in the interaction classification when
composition supplies them. Classify changes to frontend file structure or
framework entry placement when composition affects those boundaries.

When a request changes, keep visible data, status and actions tied to the
same known identity. If results for A remain visible while B loads, identify
them as A and make any allowed action explicitly target A. Otherwise make
that action unavailable. A late response for A cannot replace the accepted B.

### Widgets and Pages

**Invariant:** design a widget as a module: bounded problem, invariants, narrow
interface, encapsulated implementation and composition. Independent subproblems
define inner owners, not consumer count. State belongs to its invariant owner;
created resources to their composition. Widget-owned state stays private; state
owned elsewhere arrives through narrow inputs/actions. Shared guarantees need
their actual coordination owner rather than automatically moving to Page/global
state. Keep orchestration and controlled rendering distinct inside widgets.

Selection, draft, availability, and operation outcome are semantic UI state even
within one widget. Proximity to markup, variable name, or short lifetime does not
assign ownership. Measurement/animation mechanics belong to the responsible
platform adapter/composition and enter the template through explicit values or
justified live context. Native/CSS mechanics such as `:hover` and `:focus-visible`
need no duplicate application state. Input value, native `open`, and animation
completion are not exemptions when they control semantic outcomes.

Composition/platform adapters obtain application store/router/locale/permission
capabilities and prepare the view interface. Context/providers/hooks are access
mechanisms, not permission to hide application state in a template. **Default:**
prepare labels, direction, presentation values, and availability at the narrow
owner; locale/theme changes flow through its current interface. A narrow configured
formatting capability is possible, but stable function identity reading hidden
mutable state is not a stable snapshot. Semantic actions may change state through
its owner. Third-party rendering providers have an explicit adapter/composition
environment and configuration owner; do not rewrite library internals or wrap
every component merely to conform.

**Default:** a Page owns a coherent screen context, its specific logic, composition,
and necessary state/lifecycle. Widgets keep their invariants; visual nesting does
not transfer state. Screen coordination belongs to the Page when it is that problem's
owner; domain responsibility stays domain-owned. **Invariant:** route, framework
entry, and Page are not automatically identical. Normalize platform inputs into
the Page interface. Different URLs do not necessarily imply different Pages;
shared URL/layout does not prove one indivisible responsibility. An adequate
existing entry needs no extra adapter. Statefulness alone does not define a Page,
and a Page does not require a PageObject, Story, or testing infrastructure.
