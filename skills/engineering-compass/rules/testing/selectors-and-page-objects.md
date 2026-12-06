# Selectors and Page Objects

**Default:** select native locators/test IDs by semantic purpose/scope, not universal
role/label/test-ID precedence. CSS position needs a structural contract. **Invariant:**
Page test IDs have one Page-private dictionary shared by UI/Page Object; Tests use
semantic APIs, not copied IDs. Semantic locators need no dictionary. Independently
prove names/state/keyboard guarantees and scope repeated instances. No global registry,
ID-per-node or stripping is prescribed. Account for any changes to interaction,
roles or presentation meaning when editing selectors.

**Invariant:** Page Objects follow semantic Page parts and expose actions/native handles,
including root navigation. They need not mirror private DOM/region/view trees or expose
both an action and a handle for every element. **Default:** use semantic interaction names, such as
`app.page.editor.toolbar.save()`. **Invariant:** Page Objects never assert, return
pass/fail or hide proof behind `verifySaved`. Observable readiness supports actions,
not the oracle; arbitrary sleeps prove no readiness. Keep private Page support;
extract sections only for independent responsibilities. Widgets need no automatic
Page Object/artificial Page, production barrel, production test dependency or Page
Object test suite.

**Default:** keep Page-relative `test/page-object.ts` and `test-ids.ts` in
private Page support, or use `internal/test-ids.ts` under the module rules.
Keep one Page Object file while sufficient. A module migration uses
`test/page-object/index.ts` under the applicable module rules and removes the
old file. Use the shared UI support rule for selection, import and delivery
boundaries. The `test` directory classifies material and needs no barrel.
Tool-fixed paths may prevail while preserving ownership.
