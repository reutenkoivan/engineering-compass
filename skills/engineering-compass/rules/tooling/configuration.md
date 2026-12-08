# Tooling configuration

**Invariant:** each requirement has one canonical owner; consumer configuration,
commands and CI project their roles, not independent policy copies. **Default:** shared
requirements stay at their shared owner; inputs/environments/entries at their native
package/application/lane owner. A shared-config package needs responsibility/lifecycle,
not a reuse threshold; sufficient configuration needs no package/factory. Keep browser/
test globals out of unrelated common bases. Types create no runtime capabilities.
Project and package configurations can each own their appropriate scope.
JavaScript acquires no mandatory TypeScript flags.

**Invariant:** verify effective configuration: merge behavior, paths, CWD, defaults and
downstream effects. An `extends`/factory import is insufficient. Regenerate derived
configuration under its accepted owner model.

When a write could select an uncertain or materially different target,
establish its effective target through read-only observation first. A local process can use a remote store through a profile,
environment override or default. Read back the resolved resources, including
the account or namespace where relevant, and match them to current authority.
An unidentified or unauthorized target leaves the write pending.
