# Tooling

Repository Verification is distinct from a product Scenario. Choose tools using
the applicable project and dependency requirements.

## Select complete owners

Read every applicable owner in full; several rows may apply. These routes refine
Tooling only. Retain other applicable and local requirements. Establish unknown facts
at their narrow owner before skipping; reclassify causal consequences, including
those without a configuration edit.

| Owner | Load for | Alone insufficient |
| --- | --- | --- |
| [Configuration](tooling/configuration.md) | Locating or assigning a requirement owner, projecting its rules into configuration, commands, or CI, or changing or evaluating effective settings, including compiler-only settings. | An established unchanged effective configuration or policy projection used solely as a fact. |
| [Automation and enforcement](tooling/automation-and-enforcement.md) | Choosing, changing, or evaluating automation, wrappers, or static enforcement, including the case for a custom mechanism. | Running an unchanged check without evaluating its mechanism. |
| [Verification](tooling/verification.md) | Planning, performing, evaluating, or reporting verification of a Tooling guarantee, including readiness, empty scope, wrappers, CI, and hooks. | Running an unchanged command without making or checking a Tooling claim. |
| [Commands and task graph](tooling/commands-graph.md) | Command purpose/scope/arguments/CWD/mode/status, wrappers, prerequisites, or direct/indirect effective-edge or prerequisite-meaning changes, including through manifests, outputs or readiness. | Unchanged graph and command policy established from affected owners; invocation of an unchanged command. |
| [Cache validity](tooling/cache.md) | Cache guarantees, inputs, environment, invalidation or output restoration. | A change with established unchanged cache guarantees. |
| [Native discovery](tooling/native-discovery.md) | Native selection or file/package additions, moves, renames and removals. Include Cache validity if the selected inputs affect it. | Content edits with established unchanged selected sets. |
| [Toolchain and installation](tooling/toolchain-installation.md) | Support ranges, execution/install pins, resolution ownership or reproduction. | Established unchanged versions and install contract. |
| [Direct dependency roles](tooling/dependency-roles.md) | Direct consumer, use, role, version source, removal or significant dependency footprint. | Established unchanged approved dependency use and role. |
| [Entries and delivery artifacts](tooling/entries-delivery.md) | Public entry mapping, generated artifacts/metadata, packing, shipped files or identity of the exact candidate. | A private move with established unchanged entry and delivery contract. |
| [Delivered documentation](tooling/delivered-documentation.md) | Self-contained package documentation, its links or examples. Include Entries and delivery artifacts when packed contents or mappings change. | Repository-only docs with established unchanged delivered contract. |
| [Release policy](tooling/release-policy.md) | Initial publication, compatibility, release/no-release intent, version or delivery policy. | Local work outside those decisions. |
| [CI and hooks](tooling/ci-hooks.md) | Effective CI, hook and workflow scope, permissions, credentials, trigger, environment or execution evidence. | Merely using established CI evidence. |

Follow responsibilities, not filenames: a manifest can change graph, cache and
delivery contracts; a CI edit can change commands, installation or artifact transfer.
An artifact or release proposal involving special authored declaration evidence
also reaches Entries and delivery artifacts and Testing’s declaration evidence
when it requires more than delivery inspection.

If native selection, build or public entry changes can expose existing Page
Objects, Stories or related support, select [Testing](testing.md) for the
shared UI support boundaries, even without an edit to that support.
