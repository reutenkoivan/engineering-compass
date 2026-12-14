# Engineering Compass release map

Each row identifies a release, its immediate predecessor, and its migration
records. Use the map to locate the record governing a legacy transition and
to verify release lineage. Resolve links in an older migration against the
package from the release that introduced it. The earlier rows identify
historical rule sources and prerequisite evidence.

| Release | Previous release | Migration files |
| --- | --- | --- |
| `d1c5f8c53ac68ae052e671348737eaed264c24bb` | — | — |
| `720ef1f62a4aaaf2fd192768f064cd56db6994c9` | `d1c5f8c53ac68ae052e671348737eaed264c24bb` | — |
| `626fe73e239bda03106e447db9e43de5f9c2f7d6` | `720ef1f62a4aaaf2fd192768f064cd56db6994c9` | — |
| `0.1.0` | `626fe73e239bda03106e447db9e43de5f9c2f7d6` | [record-approved-revision.md](migrations/record-approved-revision.md) |
| `0.2.0` | `0.1.0` | [migrate-to-release-channel.md](migrations/migrate-to-release-channel.md) |
| `0.3.0` | `0.2.0` | [use-active-global-version.md](migrations/use-active-global-version.md) |
| `0.4.0` | `0.3.0` | [reconcile-project-policy.md](migrations/reconcile-project-policy.md) |
| `0.5.0` | `0.4.0` | — |
| `0.6.0` | `0.5.0` | [verify-structure-transition.md](migrations/verify-structure-transition.md) |
| `0.7.0` | `0.6.0` | [reconcile-v0-7-0-practices.md](migrations/reconcile-v0-7-0-practices.md) |
| `0.8.0` | `0.7.0` | [reconcile-isolated-workflow-reviews.md](migrations/reconcile-isolated-workflow-reviews.md), [reconcile-dependent-evidence-assessments.md](migrations/reconcile-dependent-evidence-assessments.md), [reconcile-workflow-coordinator.md](migrations/reconcile-workflow-coordinator.md), [reconcile-supported-paths.md](migrations/reconcile-supported-paths.md) |
| `0.9.0` | `0.8.0` | [reconcile-work-orders.md](migrations/reconcile-work-orders.md) |
