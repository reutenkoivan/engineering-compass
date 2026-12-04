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
| [Cache and discovery](tooling/cache-discovery.md) | Cache guarantees, inputs/environment/output restoration, native selection/packing scope, or file/package additions, moves, renames and removals. | Content edits with established unchanged selected sets and cache guarantees; running an unchanged selector. |
| [Toolchain and dependencies](tooling/toolchain-dependencies.md) | Support ranges, execution/install pins, resolution ownership/reproduction, or dependency use/role/version/removal and footprint. | Existing approved dependencies/toolchain with established unchanged roles and install contract. |
| [Entries and delivery artifacts](tooling/entries-delivery.md) | Public entry mapping, generated artifacts/metadata, packaging or delivered contract evidence, candidate correspondence, consumer docs/path usability or examples. | A private file move with established unchanged entry map and artifact/documentation contracts. |
| [Release and CI](tooling/release-ci.md) | Establishing initial publication/delivery, release/no-release intent under an accepted delivery/version policy, compatibility comparison, or CI/hooks/workflow scope, permissions, credentials, environment and evidence. | Local work outside a delivery/version decision with established unchanged CI/hooks; merely using existing CI evidence. |

Follow responsibilities, not filenames: a manifest can change graph, cache and
delivery contracts; a CI edit can change commands, installation or artifact transfer.
An artifact or release proposal involving special authored declaration evidence
also reaches Entries and delivery artifacts.
