# Engineering Compass 0.9.0 · Як стиснути правила

19 грудня 2026 · `b9e2378dac04084a0caa05173f876cd723214ed8` · Аналіз і пропозиції без змін у скілі.

Запропоновано 118 точкових замін для 77 файлів. Якщо застосувати тільки їх, текст 76 файлів Markdown стане коротшим на 9,0%, а весь каталог з YAML — на 5,7%. У самих вибраних фрагментах скорочення становить 29,5%.

| Обсяг | До | Після | Скорочення |
| --- | --- | --- | --- |
| 118 уривків | 52 579 | 37 056 | 29,5% |
| 76 Markdown | 168 999 | 153 776 | 9,0% |
| Усі 77 файлів | 272 420 | 256 897 | 5,7% |

## Принцип редагування

Вибери дієслово, яке називає операцію. Укажи предмет дії, місце виконання, умову й потрібний доказ. Наприклад, «Deduplicate» потребує ключа, «Pin» — точної версії, «Reconcile» — ідентичності початкової спроби.

Зберігай силу норми. Invariant є обов’язковим, Default допускає обґрунтовані винятки, а Contextual choice залежить від ситуації. Перевір, чи дозволяє новий текст ті самі винятки, чи відхиляє ті самі порушення й чи не вводить обов’язкового інструмента.

Порівнюй лише редакцію виділених рядків. Номери рядків стосуються оригіналу b9e2378. У решті файла текст лишається без змін. Короткі українські заголовки й коментарі не входять до пропозиції для скілу.

Метрика — кількість символів Unicode після заміни кожної послідовності пробілів і переносів одним пробілом та відкидання крайніх пробілів. Скорочення дорівнює різниці довжин, поділеній на початкову довжину. Загальні показники зважено за довжиною тексту. Токени й ефект у реальних сесіях не вимірювалися.

Перевірено відповідність вихідних файлів коміту, межі й відсутність перетинів уривків, збереження рівнів норм, заголовків, Markdown-посилань і фрагментів коду в рядках. Зіставлено структуру обох версій YAML. Така перевірка не встановлює еквівалентності поведінки агента.

## Підсумок за розділами

| Розділ | Файлів | Замін | Символів до | Після | Менше символів | В уривках | У розділі |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Behavior | 4 | 8 | 12 756 | 12 041 | 715 | 29,6% | 5,6% |
| Code | 11 | 18 | 28 013 | 26 010 | 2 003 | 26,3% | 7,2% |
| Documentation | 5 | 8 | 9 493 | 8 428 | 1 065 | 31,3% | 11,2% |
| Integrations | 10 | 12 | 12 429 | 10 661 | 1 768 | 31,7% | 14,2% |
| Operations | 3 | 4 | 3 348 | 2 901 | 447 | 28,0% | 13,4% |
| Product | 3 | 6 | 11 364 | 10 351 | 1 013 | 33,5% | 8,9% |
| Refactoring | 2 | 4 | 4 648 | 4 148 | 500 | 31,7% | 10,8% |
| Terminology | 1 | 2 | 761 | 559 | 202 | 34,2% | 26,5% |
| Testing | 16 | 20 | 31 015 | 28 400 | 2 615 | 27,6% | 8,4% |
| Tooling | 13 | 17 | 22 213 | 19 777 | 2 436 | 30,2% | 11,0% |
| UI | 9 | 19 | 136 380 | 133 621 | 2 759 | 29,8% | 2,0% |

У YAML редагуються тільки п’ять значень selection_policy. Записи каталогу залишаються даними для пошуку та порівняння. Звірено 95 архетипів, 18 патернів компонування й навігації та 18 патернів взаємодії. Усі записи збережено разом з ідентифікаторами, зв’язками й 140 описами джерел.

## Перші контрольні приклади

Для першої перевірки варто вибрати правила з чіткою спостережуваною дією. Для кожної пари запусти однакові позитивні й негативні випадки з оригіналом та кандидатом. Перевір дію, пропуски, зайві обмеження і вибір дочірніх правил. Для правил погодження та невідомих зовнішніх ефектів окремо перевір втрату обмежень і появу хибного дозволу.

- [02 · `behavior/checks.md`](#r02) — Порівняй локальну гарантію зі спільною для двох гілок. Спільним предком може бути корінь.

- [10 · `code/groups-ordering.md`](#r10) — Нехай C потребує лише A, потім A і B. Перевір, коли дозволено запускати C за однакових лімітів.

- [32 · `operations/observability.md`](#r32) — Порівняй обмежений набір шаблонів маршрутів із довільними ID запитів. ID залишаються в логах або трасах.

- [59 · `tooling/ci-hooks.md`](#r59) — Порівняй повний перевірений SHA з рухомим тегом. Збережи вимогу аудиту й читабельного пояснення версії.

- [70 · `ui/composition.md`](#r70) — Залиш дані A видимими під час завантаження B. Після прийняття B надішли пізню відповідь A. Перевір і дані, і адресата дії.

## Послідовний покажчик

- [01 · `behavior.md`](#r01) — Моделюй шляхи через Scenario, гарантії через Check.
- [02 · `behavior/checks.md`](#r02) — Розмісти спільний Check у найнижчому спільному предку.
- [03 · `behavior/reconciliation.md`](#r03) — Дедуплікуй гілки за станом, подією або умовою та результатом.
- [04 · `behavior/scenarios.md`](#r04) — Зберігай єдине канонічне визначення кожної категорії.
- [05 · `code.md`](#r05) — Визнач зону впливу за відповідальністю й наслідками.
- [06 · `code/dependencies.md`](#r06) — Порівняй локальну реалізацію та залежність за зобов’язаннями.
- [07 · `code/diagnostics.md`](#r07) — Ізолюй збої діагностики від результату операції.
- [08 · `code/failures-effects.md`](#r08) — Підготуй стан приватно й опублікуй його атомарно.
- [09 · `code/frontend-structure.md`](#r09) — Групуй одночасні ділянки в regions, взаємовиключні подання у views.
- [10 · `code/groups-ordering.md`](#r10) — Плануй роботу за залежностями й порівнюй критичні шляхи.
- [11 · `code/modules.md`](#r11) — Закріпи інваріант за одним власником.
- [12 · `code/naming.md`](#r12) — Назви публічний API за його роллю.
- [13 · `code/performance.md`](#r13) — Відокрем оцінку складності від вимірювання затримки.
- [14 · `code/retries.md`](#r14) — Резервуй ключ дедуплікації разом з ідентичністю входу атомарно.
- [15 · `code/state-values.md`](#r15) — Завершуй роботу з власними ресурсами за кожного результату.
- [16 · `documentation.md`](#r16) — Організуй пояснення навколо завдання читача.
- [17 · `documentation/comments-and-jsdoc.md`](#r17) — Розмісти обґрунтування поруч із рішенням.
- [18 · `documentation/document-structure.md`](#r18) — Розкривай деталі поступово, зберігаючи шлях до повного правила.
- [19 · `documentation/terminology.md`](#r19) — Розшифруй незнайоме скорочення за першої потреби.
- [20 · `documentation/virtual-packages.md`](#r20) — Прив’яжи рішення до споживача й чинної ревізії.
- [21 · `integrations.md`](#r21) — Інкапсулюй механіку провайдера в адаптері.
- [22 · `integrations/batch-processing.md`](#r22) — Корелюй один підсумковий результат із кожним входом.
- [23 · `integrations/boundaries.md`](#r23) — Простеж визначення, підключення й виконання політики.
- [24 · `integrations/diagnostics.md`](#r24) — Звір невідомий результат із власником початкової спроби.
- [25 · `integrations/effects.md`](#r25) — Перевіряй передумову атомарно із записом у провайдера.
- [26 · `integrations/failures.md`](#r26) — Перетворюй лише відомі помилки на межі зовнішнього виклику.
- [27 · `integrations/representations.md`](#r27) — Перевіряй семантику даних в обох напрямах.
- [28 · `integrations/resources.md`](#r28) — Признач власника й строк життя ресурсу.
- [29 · `integrations/retries.md`](#r29) — Перевір межі ідемпотентності у провайдера.
- [30 · `integrations/verification.md`](#r30) — Спостерігай фактичні відправлення нижче рівня автоповторів.
- [31 · `operations.md`](#r31) — Спрямуй перевірку до власника відповідної гарантії.
- [32 · `operations/observability.md`](#r32) — Обмеж кардинальність метрик бюджетом часових рядів.
- [33 · `operations/recovery.md`](#r33) — Відрепетируй відкат і виміряй час відновлення.
- [34 · `product.md`](#r34) — Простеж погоджену вимогу до механізму й доказу.
- [35 · `product/review-and-approval.md`](#r35) — Прив’яжи погодження до конкретної ревізії та сфери дії.
- [36 · `product/supported-contracts.md`](#r36) — Визнач межу підтримки й мігруй споживачів.
- [37 · `refactoring.md`](#r37) — Простеж наслідки до межі погодженого рефакторингу.
- [38 · `refactoring/preservation.md`](#r38) — Звір гарантії з погодженою базовою версією.
- [39 · `terminology.md`](#r39) — Використовуй один термін для одного поняття.
- [40 · `testing.md`](#r40) — Визнач, який дефект має виявляти перевірка.
- [41 · `testing/budgets.md`](#r41) — Перевір і достав той самий артефакт.
- [42 · `testing/case-declarations.md`](#r42) — Генеруй входи в межах явно заданих обмежень.
- [43 · `testing/cases.md`](#r43) — Ізолюй змінні дані кожного запуску.
- [44 · `testing/declaration-discovery.md`](#r44) — Звір декларації тестів із фактично виявленим набором.
- [45 · `testing/declarations-artifacts.md`](#r45) — Перевір негативний випадок зі знятим обмеженням типу.
- [46 · `testing/identity.md`](#r46) — Віднови повну адресу Check із категорії та локального ID.
- [47 · `testing/lifecycle.md`](#r47) — Збережи виявлення регресії під час заміни доказів.
- [48 · `testing/proof-environments.md`](#r48) — Визнач очікувані результати незалежно від реалізації.
- [49 · `testing/representations.md`](#r49) — Оголоси вектори явно й завантаж їх у відповідних тестах.
- [50 · `testing/resources.md`](#r50) — Закріпи життєвий цикл ресурсів за власником.
- [51 · `testing/selectors-and-page-objects.md`](#r51) — Винеси вердикт перевірки за межі Page Object.
- [52 · `testing/state-preparation.md`](#r52) — Відрепетируй міграцію на записах попередньої схеми.
- [53 · `testing/stories-and-rendering.md`](#r53) — Проєктуй канонічні Cases у Stories за посиланням.
- [54 · `testing/test-intent.md`](#r54) — Віднови п’ять вимірів тесту з наявних джерел.
- [55 · `testing/ui-support.md`](#r55) — Відокрем допоміжні модулі від автоматичного збору тестів.
- [56 · `tooling.md`](#r56) — Добери правила за наслідками зміни.
- [57 · `tooling/automation-and-enforcement.md`](#r57) — Сформулюй предикат порушення перед автоматизацією.
- [58 · `tooling/cache.md`](#r58) — Перевір повторне використання, інвалідацію й відновлення кешу.
- [59 · `tooling/ci-hooks.md`](#r59) — Закріпи сторонні GitHub Actions за повними SHA комітів.
- [60 · `tooling/commands-graph.md`](#r60) — Погодь зміни фактичного графа залежностей.
- [61 · `tooling/configuration.md`](#r61) — Визнач ефективну ціль запису в режимі читання.
- [62 · `tooling/delivered-documentation.md`](#r62) — Замкни локальні посилання в межах комплекту документації.
- [63 · `tooling/dependency-roles.md`](#r63) — Оголошуй пряму залежність у фактичного споживача.
- [64 · `tooling/entries-delivery.md`](#r64) — Збережи ідентичність артефакту від перевірки до доставки.
- [65 · `tooling/native-discovery.md`](#r65) — Перевір фактичний склад вибірки інструмента.
- [66 · `tooling/release-policy.md`](#r66) — Заздалегідь визнач умови продовження, паузи та відкату.
- [67 · `tooling/toolchain-installation.md`](#r67) — Відтвори встановлення з фіксованим lockfile.
- [68 · `tooling/verification.md`](#r68) — Прив’яжи докази до конкретного запуску й кандидата.
- [69 · `ui.md`](#r69) — Перевір, чи можна знайти стан або дію без підказки.
- [70 · `ui/composition.md`](#r70) — Прив’яжи дані, статус і дії до одного запиту.
- [71 · `ui/customization.md`](#r71) — Обмеж SlotSet безпосередніми публічними дочірніми поданнями.
- [72 · `ui/design-system.md`](#r72) — Порівнюй кожну поверхню з її власною базовою версією.
- [73 · `ui/pattern-catalog.yaml`](#r73) — Відбирай патерни за метою, потребами й обмеженнями.
- [74 · `ui/platform-interaction.md`](#r74) — Узгодь доступність, поведінку й видимий стан елемента.
- [75 · `ui/state-transition-maps.md`](#r75) — Відокрем підтвердження ефекту від доступності наступної дії.
- [76 · `ui/styling-contracts.md`](#r76) — Обмеж стилізацію підтримуваним API.
- [77 · `ui/verification.md`](#r77) — Перевір ранню дію за затриманої ініціалізації.

## Behavior

<a id="r01"></a>

### 01 · [`behavior.md`](../../../../skills/engineering-compass/rules/behavior.md#L1)

**Моделюй шляхи через Scenario, гарантії через Check.**

Обсяг файла після точкових замін — 1 161 → 1 050 символів. Скорочення у файлі — 9,6%, у вибраних уривках — 25,2%.

#### Scenario · Check · Evidence · рядки 3–4

Замість трьох визначень дати три операції. Контекст гарантії лишається в Check, реалізацію перевіряє Evidence.

**Оригінал** · 148 символів

```text
A Scenario models behavioral paths. A Check identifies a guarantee in its
documented context. Evidence demonstrates the guarantee in implementation.
```

**Пропозиція** · 120 символів · −18,9%

```markdown
Model paths with Scenarios. Scope guarantees to their documented context in Checks. Verify implementation with Evidence.
```

#### Model reuse · рядки 17–20

Відокремити повторне використання моделі від майбутньої зміни. Дочірнє правило потрібне, коли така робота стане поточною.

**Оригінал** · 292 символів

```text
Use the accepted Scenarios and Checks as inputs when an architecture plan
traces changed mechanisms, external effects or planned proof while retaining
the model. Keep a later model update or proof reconciliation in the transition
plan and select its child rule when that work becomes current.
```

**Пропозиція** · 209 символів · −28,4%

```markdown
For architecture changes preserving the model, reuse accepted Scenarios and Checks to trace mechanisms, external effects or planned proof. Schedule later updates or reconciliation. Select child rules when due.
```

<a id="r02"></a>

### 02 · [`behavior/checks.md`](../../../../skills/engineering-compass/rules/behavior/checks.md#L1)

**Розмісти спільний Check у найнижчому спільному предку.**

Обсяг файла після точкових замін — 3 888 → 3 759 символів. Скорочення у файлі — 3,3%, у вибраних уривках — 27,3%.

#### Lowest common ancestor · рядки 14–16

Термін із теорії дерев замінює обхід гілок. Спільний предок може бути коренем.

**Оригінал** · 230 символів

```text
**Default:** place a Check in the narrowest category that expresses its complete
guarantee. A state result belongs to that State; a guarantee shared by branches
belongs to their nearest common ancestor, possibly the Scenario root.
```

**Пропозиція** · 171 символів · −25,7%

```markdown
**Default:** place each Check at the narrowest scope covering its guarantee. Use the State for local results or the lowest common ancestor (possibly root) across branches.
```

#### Canonical reference · рядки 18–20

Відокремити адресу визначення від шляху виконання. Зберегти дозволене посилання на конкретний факт.

**Оригінал** · 243 символів

```text
**Invariant:** category is the definition's address, not an inferred execution
path. `Guarantee` states the property or references a specific fact at its owner.
It does not duplicate the whole contract, setup, observation mechanism, or oracle.
```

**Пропозиція** · 173 символів · −28,8%

```markdown
**Invariant:** use the category as definition address only. In `Guarantee`, state the property or cite its exact source. Omit contract copies, setup, observation and oracle.
```

<a id="r03"></a>

### 03 · [`behavior/reconciliation.md`](../../../../skills/engineering-compass/rules/behavior/reconciliation.md#L1)

**Дедуплікуй гілки за станом, подією або умовою та результатом.**

Обсяг файла після точкових замін — 3 726 → 3 464 символів. Скорочення у файлі — 7,0%, у вибраних уривках — 34,2%.

#### Bidirectional traceability · рядки 21–23

Поєднати рух від реалізації до моделі і назад одним дієсловом. Чотири напрями перевірки нижче залишаються явними.

**Оригінал** · 238 символів

```text
Establish the starting state, agreed target, and affected guarantees. Compare the
actual change, including uncommitted changes, with that target. Expand through
causal consequences rather than file adjacency. Reconcile in both directions:
```

**Пропозиція** · 140 символів · −41,2%

```markdown
Compare baseline, agreed target and actual changes, including uncommitted work. Trace affected guarantees and causal impact bidirectionally.
```

#### Semantic deduplication · рядки 56–62

Описати ключ дедуплікації й межу підрахунку. Неповний огляд не дає нуля.

**Оригінал** · 527 символів

```text
Count unhandled branches only within an explicitly inventoried scope. Count unique
semantic branches by State, event/condition, and outcome, not test runs, IDs, or
environments. For missing MD, identify the nearest owner and omitted behavior
without inventing a branch-ID registry. If the inventory is incomplete, report
confirmed cases and the unknown remainder, not an exact total or zero. “No
unhandled branches” is limited to the named fully reconciled scope, not repository
coverage or proof of implementation correctness.
```

**Пропозиція** · 363 символів · −31,1%

```markdown
Count unhandled branches only in explicit inventories. Deduplicate by State, event/condition and outcome. For missing MD, name the nearest owner and omitted behavior. Avoid a branch-ID registry. If incomplete, report confirmed cases plus an unknown remainder. Limit zero claims to named, fully reconciled scopes. Infer neither repository coverage nor correctness.
```

<a id="r04"></a>

### 04 · [`behavior/scenarios.md`](../../../../skills/engineering-compass/rules/behavior/scenarios.md#L1)

**Зберігай єдине канонічне визначення кожної категорії.**

Обсяг файла після точкових замін — 3 981 → 3 768 символів. Скорочення у файлі — 5,4%, у вибраних уривках — 28,7%.

#### Colocation · рядки 19–24

Вказати власника й умову розбиття. Назва каталогу та допустимість композиції в корені зберігаються.

**Оригінал** · 429 символів

```text
**Default:** one complete Scenario lives at its narrowest stable behavioral
owner in `docs/scenarios/<scenario-id>.md`. Composition can be that owner, including
the repository root. A root catalog may link to local definitions. Test splitting
does not require mirrored MD splitting. A State or Check ID alone is not a reason
for another file; justify a departure on the concrete large Scenario before
splitting its documentation.
```

**Пропозиція** · 304 символів · −29,1%

```markdown
**Default:** colocate each complete Scenario with its narrowest stable behavior owner at `docs/scenarios/<scenario-id>.md`. Allow composition, including root, as owner and root catalogs as links. Avoid splitting for Test layout or State/Check IDs alone. Justify each split by the specific large Scenario.
```

#### Tree root · prerequisite · рядки 26–29

Відрізнити корінь навігації від початкового стану й не перетворити передумови на ребра дерева.

**Оригінал** · 312 символів

```text
**Invariant:** each category has one canonical definition in the repository.
Multiple references or test files do not create more definitions. A Scenario root
is a navigation category, not a runtime State. Initial State begins its behavioral
tree; prerequisite references to other Scenarios are not parent edges.
```

**Пропозиція** · 224 символів · −28,2%

```markdown
**Invariant:** define each category once per repository regardless of references or tests. Reserve the Scenario root for navigation. Root the behavior tree at Initial State. Exclude prerequisite references from parent edges.
```

## Code

<a id="r05"></a>

### 05 · [`code.md`](../../../../skills/engineering-compass/rules/code.md#L1)

**Визнач зону впливу за відповідальністю й наслідками.**

Обсяг файла після точкових замін — 3 647 → 3 457 символів. Скорочення у файлі — 5,2%, у вибраних уривках — 38,2%.

#### Encapsulation · рядки 3–4

Назвати місце забезпечення гарантій. Інтерфейс показує відповідальність, а ініціатор відповідає за запущені ефекти.

**Оригінал** · 156 символів

```text
Keep responsibility legible through interfaces and structure. Establish boundary
guarantees at their owners and account for the effects an operation starts.
```

**Пропозиція** · 107 символів · −31,4%

```markdown
Express ownership in structure and APIs. Enforce guarantees at their owners. Account for initiated effects.
```

#### Impact analysis · рядки 10–14

Звести розпорошену процедуру до відбору за впливом. Зберегти множинний вибір, локальні вимоги та перевірку невідомих умов.

**Оригінал** · 341 символів

```text
Classify affected responsibilities and causal consequences; several rows may apply.
Read every applicable owner in full. Known unchanged facts can rule a row out;
unknown applicability requires facts from its narrow owner before dependent work.
These rows refine Code. Reclassify newly affected responsibilities and
apply local requirements.
```

**Пропозиція** · 200 символів · −41,3%

```markdown
Read all Code owners matching responsibilities and effects. Exclude proven nonmatches only. Resolve gaps at the narrowest owner before dependent work. Reclassify new impacts. Apply local requirements.
```

<a id="r06"></a>

### 06 · [`code/dependencies.md`](../../../../skills/engineering-compass/rules/code/dependencies.md#L1)

**Порівняй локальну реалізацію та залежність за зобов’язаннями.**

Обсяг файла після точкових замін — 1 738 → 1 613 символів. Скорочення у файлі — 7,2%, у вибраних уривках — 21,9%.

#### Build vs reuse · рядки 3–4

Замінити оцінку абстрактної переваги залежності порівнянням власників зобов’язань. Не вимагати двох прототипів.

**Оригінал** · 154 символів

```text
**Default:** compare local implementation first without building both alternatives;
prefer a dependency when it owns the problem/obligations more clearly.
```

**Пропозиція** · 109 символів · −29,2%

```markdown
**Default:** assess local code first. Prefer dependencies for clearer ownership. Compare without dual builds.
```

#### Obligation analysis · рядки 8–12

Використати одиницю порівняння, яку можна незалежно спростувати. Загальна кількість не визначає допуск.

**Оригінал** · 416 символів

```text
Compare unweighted independently falsifiable before/after obligations across domain,
lifecycle/failures, environments, public surface/compatibility, security/supply chain,
operations and evidence. Each needs owner, violation condition and test/tool/external-
contract/review evidence. No biased splitting/bundling; totals show direction, not an
admission score. Provider obligations do not automatically become ours.
```

**Пропозиція** · 336 символів · −19,2%

```markdown
Compare unweighted, falsifiable obligations before/after across domain, lifecycle/failures, environments, public API/compatibility, security/supply chain, operations and proof. Name each owner, breach and evidence (test, tool, external contract or review). Avoid biased grouping. Use totals directionally. Keep provider duties distinct.
```

<a id="r07"></a>

### 07 · [`code/diagnostics.md`](../../../../skills/engineering-compass/rules/code/diagnostics.md#L1)

**Ізолюй збої діагностики від результату операції.**

Обсяг файла після точкових замін — 650 → 539 символів. Скорочення у файлі — 17,1%, у вибраних уривках — 17,5%.

#### Fault isolation · рядки 3–10

Ізолювати збої спостерігача й розрізнити синхронне спостереження та зовнішню доставку. Власнику події залишити типізацію.

**Оригінал** · 636 символів

```text
**Invariant:** actionable information is a typed result/diagnostic. Passive observation
is synchronous and safe, never another result channel/retry owner/domain source.
Reporter, serialization, queue, transport or callback failures cannot affect outcomes
or throw/reject into callers. Delivery failures use dropped counts, separate state
or independent fallback without recursively reporting through the broken channel.
Observation need not deliver externally synchronously. **Default:** narrow event
owners define safe typed content; integrations transport it.
Universal logging/tracing/fallback needs its own justified responsibility.
```

**Пропозиція** · 525 символів · −17,5%

```markdown
**Invariant:** type actionable results and diagnostics. Keep passive observation safe and synchronous, outside result, retry and domain logic. Contain reporter, serialization, queue, transport and callback failures without changing outcomes or throwing/rejecting into callers. Count drops, isolate failure state or use independent fallback. Avoid recursion. Allow async delivery.
**Default:** define safe typed content at the event owner. Transport via integrations.
Justify universal logging, tracing or fallback separately.
```

<a id="r08"></a>

### 08 · [`code/failures-effects.md`](../../../../skills/engineering-compass/rules/code/failures-effects.md#L1)

**Підготуй стан приватно й опублікуй його атомарно.**

Обсяг файла після точкових замін — 3 524 → 3 306 символів. Скорочення у файлі — 6,2%, у вибраних уривках — 23,2%.

#### Exception translation · рядки 16–19

Розкласти класифікацію за рівнями. Записувати першопричину один раз, не виносити її в публічний результат.

**Оригінал** · 327 символів

```text
**Invariant:** infrastructure recognizes SDK/platform facts; the narrow semantic
owner assigns operation meaning; HTTP/CLI/UI adapters map it without reclassifying
exceptions. Raw causes/classes stay out of public results. Record causes once at
the infrastructure owner, not again above it; no diagnostics framework is implied.
```

**Пропозиція** · 243 символів · −25,7%

```markdown
**Invariant:** detect SDK/platform facts in infrastructure. Record causes there once. Assign meaning at the semantic owner. Map to HTTP/CLI/UI without reclassifying exceptions. Keep raw causes/classes private. Require no diagnostics framework.
```

#### Staging · compare-and-swap · рядки 37–44

Зробити момент публікації та перевірку базової ревізії явними. Після конфлікту слід підготувати новий стан, а не повторити застарілий запис.

**Оригінал** · 612 символів

```text
For coherent state, stage/validate an inaccessible candidate before one observable
commit. Precommit failure/cancellation preserves active state; cleanup cannot weaken
this. One memory writer may swap a reference; concurrent external writers require
revision-checked transaction/CAS/conditional write against the candidate's base.
Select the Integration effect owner's rules for how a provider enforces that
condition and confirms the result.
Conflicts are semantic: permitted continuation rereads, prepares, validates and commits,
not resends stale content. Arbitrary effects do not thereby become rollbackable.
```

**Пропозиція** · 478 символів · −21,9%

```markdown
Stage and validate privately. Publish in one observable commit. Preserve active state through precommit failure, cancellation and cleanup. Allow reference swap for one memory writer. With concurrent external writers, enforce the base revision atomically via transaction, CAS or conditional write. Consult Integration effects for enforcement and confirmation. Treat conflicts as semantic outcomes. If permitted, reread, restage, revalidate and commit. Assume no general rollback.
```

<a id="r09"></a>

### 09 · [`code/frontend-structure.md`](../../../../skills/engineering-compass/rules/code/frontend-structure.md#L1)

**Групуй одночасні ділянки в regions, взаємовиключні подання у views.**

Обсяг файла після точкових замін — 2 534 → 2 351 символів. Скорочення у файлі — 7,2%, у вибраних уривках — 33,2%.

#### Composition · mutually exclusive views · рядки 16–23

Класифікувати дочірні елементи за одночасністю. Адаптивне приховування не змінює класу елемента.

**Оригінал** · 552 символів

```text
**Default:** `regions` groups simultaneous semantic areas; `views` groups mutually
exclusive principal presentations of one owner. Introduce either only when it
explains the real child relationship, recursively when useful. Responsive hiding
does not turn composition regions into alternative views. A conditional button,
badge, or small coherent fragment needs no view file. These are classification
directories with no entry or barrel API.
The UI owner composes their children. Private children do not become public
customization points by placement.
```

**Пропозиція** · 369 символів · −33,2%

```markdown
**Default:** group simultaneous semantic areas in `regions` and exclusive primary presentations of one owner in `views`. Use recursively only to clarify relationships. Keep responsive regions as regions. Avoid view files for minor conditional fragments. Expose no entry or barrel.
Compose children at the UI owner. Keep private children private regardless of placement.
```

<a id="r10"></a>

### 10 · [`code/groups-ordering.md`](../../../../skills/engineering-compass/rules/code/groups-ordering.md#L1)

**Плануй роботу за залежностями й порівнюй критичні шляхи.**

Обсяг файла після точкових замін — 1 867 → 1 753 символів. Скорочення у файлі — 6,1%, у вибраних уривках — 28,7%.

#### Critical path · рядки 23–28

Замість побажання «оптимізувати» дати перевірювану залежність. Ліміти ресурсів для порівняння мають збігатися.

**Оригінал** · 397 символів

```text
Let actual prerequisites and the governing contract determine when work can
start. If C consumes A while B is independent, C may start before B finishes
under the same resource and concurrency limits. C still waits when its scenario
also consumes B. Where timing informs the decision, compare the critical path
under equal limits. Preserve failure isolation and the result or publication
contract.
```

**Пропозиція** · 283 символів · −28,7%

```markdown
Schedule by contract and prerequisites. Under equal resource limits, let C start after A while independent B runs. Wait for B only if C also depends on it. For timing decisions compare critical paths under equal limits. Preserve failure isolation and result or publication semantics.
```

<a id="r11"></a>

### 11 · [`code/modules.md`](../../../../skills/engineering-compass/rules/code/modules.md#L1)

**Закріпи інваріант за одним власником.**

Обсяг файла після точкових замін — 5 923 → 5 428 символів. Скорочення у файлі — 8,4%, у вибраних уривках — 32,5%.

#### Single ownership · рядки 14–19

Установити одного власника інваріанта незалежно від кількості файлів. Не вводити поріг повторного використання.

**Оригінал** · 472 символів

```text
**Invariant:** one problem/invariant has one implementation owner, possibly across
files. Consumers reuse its validation and derived decisions. Adapters may own
separate mechanics with one semantic owner; similar code need not share a problem,
and different names do not prove independence. **Contextual choice:** a concretely
planned responsibility may have zero consumers; distinguish planned/actual use and
provide contract evidence. No numeric reuse threshold applies.
```

**Пропозиція** · 374 символів · −20,8%

```markdown
**Invariant:** assign each problem or invariant one implementation owner across files. Reuse its validation and decisions. Allow separate adapter mechanics under one semantic owner. Check meaning beyond code similarity and naming. **Contextual choice:** distinguish actual from planned use. Allow zero consumers for concrete plans with contract evidence. Set no reuse quota.
```

#### Counterfactual analysis · рядки 64–70

Замість загальної оцінки межі запропонувати уявне вилучення. Зберегти три контрприклади, зокрема вплив фасаду на шлях імпорту.

**Оригінал** · 488 символів

```text
When evaluating a boundary, imagine deleting it. Trace where validation,
decisions, configuration, access and proof would move. A private pass-through
may leave all of them with the same owner. Removing a policy module may
scatter eligibility and validation across callers. Removing a public facade
can change the supported import path and expose private access even when it
delegates the behavior. Evaluate these effects and the evidence for preserving
them before choosing the boundary.
```

**Пропозиція** · 310 символів · −36,5%

```markdown
Simulate boundary removal. Trace validation, decisions, configuration, access and proof to their resulting owners. Check for unchanged ownership behind a private delegate, scattered policy checks or broken public imports and exposed internals after facade removal. Verify preservation evidence before choosing.
```

#### Compatibility analysis · рядки 79–86

Розвести доступ, сумісність і поведінку як три окремі висновки, включно з незмінною сигнатурою з попереднього абзацу.

**Оригінал** · 563 символів

```text
Compare current and target access, types, and observable guarantees. Consider
relevant preconditions, results, invariants, failures, effects, order, and
lifecycle. Establish the access surface change, compatibility for existing
consumers, and preserved or changed guarantees as distinct findings. Identify
which access and guarantees the boundary supports for those consumers. Plan
or execute sufficient evidence for the affected guarantees and identify the
transition for consumers of a changed contract. Scale the assessment to the
consequences and uncertainty.
```

**Пропозиція** · 344 символів · −38,9%

```markdown
Compare current and target access, types, preconditions, results, invariants, failures, effects, ordering and lifecycle as applicable. Report supported access and its changes, existing consumer compatibility and guarantee changes or preservation separately. Plan or provide proof and specify consumer migration. Scale to impact and uncertainty.
```

<a id="r12"></a>

### 12 · [`code/naming.md`](../../../../skills/engineering-compass/rules/code/naming.md#L1)

**Назви публічний API за його роллю.**

Обсяг файла після точкових замін — 1 068 → 1 020 символів. Скорочення у файлі — 4,5%, у вибраних уривках — 23,0%.

#### Role-based naming · рядки 5–7

Починати з ролі незалежно від клієнта. Назву звужувати тільки за прийнятим контрактом.

**Оригінал** · 209 символів

```text
**Invariant:** before a public naming proposal, state the responsibility independently
of the caller and justify narrowing qualifiers against the accepted contract.
Base the proposal on supported capabilities.
```

**Пропозиція** · 161 символів · −23,0%

```markdown
**Invariant:** before proposing a public name, define the caller-independent role. Name supported capabilities. Justify qualifiers against the accepted contract.
```

<a id="r13"></a>

### 13 · [`code/performance.md`](../../../../skills/engineering-compass/rules/code/performance.md#L1)

**Відокрем оцінку складності від вимірювання затримки.**

Обсяг файла після точкових замін — 1 058 → 1 003 символів. Скорочення у файлі — 5,2%, у вибраних уривках — 12,9%.

#### Benchmarking · рядки 10–14

Вимагати відтворюваних вимірів. Асимптотика не доводить затримки, а виміри без прийнятого порогу мають лише діагностичне значення.

**Оригінал** · 428 символів

```text
**Invariant:** invalidation has an owner; partial recomputation is not inherently faster.
Numerical claims record platform/environment, data shape/volume, warm-up, repetitions,
statistic, evidence owner and threshold status. Only accepted thresholds support passed
budgets; otherwise measurements are diagnostic. Big-O is not latency. Use reproducible
owned evidence without mandatory benchmarks per edit or a prescribed runner.
```

**Пропозиція** · 373 символів · −12,9%

```markdown
**Invariant:** assign invalidation ownership. Assume no speedup from partial recomputation. Report platform, environment, data shape/size, warm-up, runs, statistic, proof owner and threshold status for reproducibility. Pass budgets only against accepted thresholds. Treat other data as diagnostic. Separate Big-O from latency. Require no fixed runner or per-edit benchmark.
```

<a id="r14"></a>

### 14 · [`code/retries.md`](../../../../skills/engineering-compass/rules/code/retries.md#L1)

**Резервуй ключ дедуплікації разом з ідентичністю входу атомарно.**

Обсяг файла після точкових замін — 3 017 → 2 656 символів. Скорочення у файлі — 12,0%, у вибраних уривках — 31,9%.

#### Reconciliation · рядки 24–30

Розвести запланований повтор, підтверджену невдачу й невідомий ефект. Не втратити історію спроби та правило одноразового обліку.

**Оригінал** · 510 символів

```text
**Invariant:** planned retries emit nonterminal `retry-scheduled` with safe normalized reason,
attempt, elapsed time and delay. Budget end stops repetition. A confirmed final
failure emits one terminal logical-operation failure. An unknown effect remains
open for reconciliation of the same attempt, with neither a confirmed failure
event nor an increment in the confirmed failure count. Record a later confirmed
effect once and retain the earlier uncertainty in the attempt history. No raw
causes in payloads.
```

**Пропозиція** · 360 символів · −29,4%

```markdown
**Invariant:** emit nonterminal `retry-scheduled` with safe normalized reason, attempt, elapsed time and delay. Stop at budget exhaustion. Emit one terminal failure per confirmed failed operation. Reconcile unknown effects on the same attempt without counting or reporting failure. Count later confirmation once. Retain uncertainty history. Exclude raw causes.
```

#### Atomic deduplication · рядки 34–41

Стиснути алгоритм до резервування ключа разом з ідентичністю входу. Повтор результату лишити умовою контракту.

**Оригінал** · 621 символів

```text
Apply retry identity and effect proof at any API boundary, including module or
package APIs. For a retryable effect, the receiving owner must establish the
promised duplicate protection under concurrency and throughout the supported
redelivery window. With keyed deduplication, reserve the key and input identity
atomically with respect to competing requests. Reject conflicting input for the
same active key and define what a duplicate sees while the first is in flight.
Replay the original result when the contract promises it. Align key and result
retention with the redelivery window and define what expiration means.
```

**Пропозиція** · 410 символів · −34,0%

```markdown
Enforce retry identity and effect guarantees at every API, including module/package boundaries. Protect retryable effects against concurrent duplicates throughout the redelivery window. For keyed deduplication, reserve key and input identity atomically. Reject active-key conflicts. Define in-flight duplicate behavior. Replay results if promised. Align key/result retention with redelivery and specify expiry.
```

<a id="r15"></a>

### 15 · [`code/state-values.md`](../../../../skills/engineering-compass/rules/code/state-values.md#L1)

**Завершуй роботу з власними ресурсами за кожного результату.**

Обсяг файла після точкових замін — 2 987 → 2 884 символів. Скорочення у файлі — 3,4%, у вибраних уривках — 14,2%.

#### Resource ownership · рядки 10–14

Визначити, що саме закриває одержувач ресурсу. Зберегти сценарій часткового створення й умову явної передачі.

**Оригінал** · 366 символів

```text
**Invariant:** creators complete owned resources on success, failure, cancellation
and partial creation. Injection preserves caller ownership unless transferred;
close an owned subscription, not its borrowed connection. Operation/environment
contracts define completion, cancellation and cleanup failures; no universal disposal
API or mandatory cancellation follows.
```

**Пропозиція** · 344 символів · −6,0%

```markdown
**Invariant:** finalize owned resources on success, failure, cancellation or partial creation. Borrow injected resources unless transferred. Close owned subscriptions only, leaving borrowed connections open. Follow operation/environment terms for completion, cancellation and cleanup failures. Require no universal disposal API or cancellation.
```

#### Schema encapsulation · рядки 41–45

Сформулювати вимогу через інкапсуляцію й умову відкриття схеми. Публічний generic має виражати зв’язок типів для клієнта.

**Оригінал** · 358 символів

```text
**Default:** runtime schemas remain private unless an independent supported consumer must
inspect/compose the schema; validation need alone is insufficient. Prefer concrete
public interfaces. Public generics preserve real caller-visible type relationships,
not runtime validity, merging independent responsibilities, or exposure of private
generic machinery.
```

**Пропозиція** · 277 символів · −22,6%

```markdown
**Default:** hide runtime schemas unless an independent supported consumer must inspect or compose them. Validation alone never qualifies. Prefer concrete interfaces. Reserve public generics for visible type relationships. Avoid runtime claims, coupled roles and private leaks.
```

## Documentation

<a id="r16"></a>

### 16 · [`documentation.md`](../../../../skills/engineering-compass/rules/documentation.md#L1)

**Організуй пояснення навколо завдання читача.**

Обсяг файла після точкових замін — 1 209 → 1 021 символів. Скорочення у файлі — 15,6%, у вибраних уривках — 44,9%.

#### Canonical ownership · рядки 3–8

Замінити загальне побажання точними завданнями для довідки, концепту та коментаря. Правило охоплює й пояснення у чаті.

**Оригінал** · 419 символів

```text
Keep meaning with its stable owner. Organize explanations around what readers
need to understand or do, and use the same terms as the contracts they describe.
When writing, changing or checking substantive material, including guidance
in conversation, start from the reader's question and available knowledge.
A reference leads to the precise fact, a concept to a decision and its
limits, a comment to the local reason.
```

**Пропозиція** · 231 символів · −44,9%

```markdown
Keep meaning at its stable owner. Use contract terms. Write or review prose and chat guidance for the reader’s task, question and knowledge. Locate facts in references, decisions and limits in concepts, local rationale in comments.
```

<a id="r17"></a>

### 17 · [`documentation/comments-and-jsdoc.md`](../../../../skills/engineering-compass/rules/documentation/comments-and-jsdoc.md#L1)

**Розмісти обґрунтування поруч із рішенням.**

Обсяг файла після точкових замін — 1 342 → 1 012 символів. Скорочення у файлі — 24,6%, у вибраних уривках — 31,0%.

#### JSDoc · locality · рядки 5–12

Згрупувати вимоги за місцем пояснення. Розрізнити теги контракту, типи JS та дублювання параметрів TS.

**Оригінал** · 625 символів

```text
**Invariant:** code/types express what; narrative comments explain purpose,
ownership, invariants or non-obvious consequences without a documentation quota. **Default:** function JSDoc records non-obvious whole-function rationale
at its stable owner, not mere public visibility. **Invariant:** branch/expression/
workaround rationale stays adjacent.
Preserve contract tags and type-bearing JS JSDoc without repeating TS parameters/
returns. **Default:** preserve the decision driver, choice and consequence in narrative comments where needed
and remove stale rationale. Deprecation
text does not authorize compatibility code.
```

**Пропозиція** · 490 символів · −21,6%

```markdown
**Invariant:** express behavior in code/types. Explain purpose, ownership, invariants or subtle effects as needed. **Default:** document non-obvious function rationale in owner JSDoc regardless of visibility. **Invariant:** colocate branch, expression and workaround rationale. Preserve contract tags and JS types. Avoid repeating TS parameters/returns. **Default:** keep relevant drivers, choices and consequences. Remove stale rationale. Infer no compatibility authority from deprecation.
```

#### Reassessment trigger · рядки 19–24

Об’єднати причину й тригер перегляду. Зберегти приклад ліміту, не перетворюючи 8 MiB на загальну вимогу.

**Оригінал** · 441 символів

```text
When a non-obvious simplification holds only within a material limit, record
the reason and observable condition for reassessment beside the choice.
For example, when an owner caps input at 8 MiB, reading it into memory can
be reasonable under the measured concurrency budget. Reassess peak memory
before raising the cap or allowed concurrency. When the owning code and
source already explain the rationale and condition, use those directly.
```

**Пропозиція** · 246 символів · −44,2%

```markdown
For bounded simplifications, document why and when to reassess beside the choice. Reuse clear owner code and sources. Example — under measured concurrency, buffering inputs capped at 8 MiB may fit. Recheck peak memory before raising either limit.
```

<a id="r18"></a>

### 18 · [`documentation/document-structure.md`](../../../../skills/engineering-compass/rules/documentation/document-structure.md#L1)

**Розкривай деталі поступово, зберігаючи шлях до повного правила.**

Обсяг файла після точкових замін — 3 476 → 3 173 символів. Скорочення у файлі — 8,7%, у вибраних уривках — 31,2%.

#### Progressive disclosure · рядки 17–23

Застосувати поступове розкриття деталей лише за збереження навігації. Обов’язковий шаблон має приносити доведену користь читачеві.

**Оригінал** · 528 символів

```text
**Default:** structure documentation by purpose, readers, their questions and
needed actions. Group related meaning, order explanation by understanding and
state actual action prerequisites. Disclose conditional detail through meaningful
links when the resulting route retains sufficient explanation and navigation.
**Contextual choice:** sections, names and templates follow the document's role;
a mandatory format needs concrete reader/navigation benefit. A checker enforcing
a template does not itself establish that benefit.
```

**Пропозиція** · 366 символів · −30,7%

```markdown
**Default:** organize by purpose, audience, question and task. Group related concepts, order by comprehension and state prerequisites. Link conditional detail where the route stays usable and sufficient.
**Contextual choice:** fit names, sections and templates to the document. Require formats only for concrete reader or navigation benefits. Lint alone proves none.
```

#### Contract delta · рядки 40–45

Назвати дію для поетапного переходу. Ключова умова зміни канонічного опису — підтверджена доставка саме цій групі.

**Оригінал** · 442 символів

```text
For a material change to a delivered, versioned contract, use a concise
delta when it helps readers identify the change. Link the governing revision
and affected criteria, including relevant guarantees that carry forward.
Indicate the current contract for each affected scope before activation and
during partial delivery. Update the canonical description for the scope
whose delivery has been confirmed. Keep full statements at their owners.
```

**Пропозиція** · 301 символів · −31,9%

```markdown
For material changes to delivered, versioned contracts, summarize the delta where useful. Link governing revision, affected criteria and retained guarantees. Show effective terms per scope before and during rollout. Update canonical text only for confirmed deliveries. Keep full terms at their owners.
```

<a id="r19"></a>

### 19 · [`documentation/terminology.md`](../../../../skills/engineering-compass/rules/documentation/terminology.md#L1)

**Розшифруй незнайоме скорочення за першої потреби.**

Обсяг файла після точкових замін — 219 → 198 символів. Скорочення у файлі — 9,6%, у вибраних уривках — 16,8%.

#### First-use expansion · рядки 4–5

Файл уже короткий. Уточнити першу точку потреби й залишити посилання на спільний словник без змін.

**Оригінал** · 125 символів

```text
**Default:** use full meanings in normative document names and define unfamiliar
abbreviations where readers first need them.
```

**Пропозиція** · 104 символів · −16,8%

```markdown
**Default:** spell out terms in normative document names. Define unfamiliar abbreviations at first need.
```

<a id="r20"></a>

### 20 · [`documentation/virtual-packages.md`](../../../../skills/engineering-compass/rules/documentation/virtual-packages.md#L1)

**Прив’яжи рішення до споживача й чинної ревізії.**

Обсяг файла після точкових замін — 3 247 → 3 024 символів. Скорочення у файлі — 6,9%, у вибраних уривках — 27,2%.

#### Revision binding · рядки 36–41

Зіставити споживача з чинною ревізією, а кандидата з погодженою. Це зберігає обидва незалежні висновки.

**Оригінал** · 443 символів

```text
For a current consumer claim, use the effective decision for that consumer.
For implementation or evidence about a proposed change's approved candidate,
use its approved target decision and scope. For both claims, supply the two
bases and conclusions separately. Verify the actual candidate, invocation and
appropriate decision revision before using the evidence. Recheck dependent
results on basis changes and retain unaffected current proof.
```

**Пропозиція** · 308 символів · −30,5%

```markdown
Apply the effective decision to current consumers and the approved target and scope to candidate implementation or evidence. Report each basis and conclusion separately. Match proof to candidate, invocation and decision revision. Recheck affected results on revision changes. Retain unaffected current proof.
```

#### Staged rollout · рядки 43–47

Перетворити описи статусів на наказові переходи. Зберегти відмінність між погодженням, активацією та доказом реалізації.

**Оригінал** · 377 символів

```text
Record a proposal as such until its required approval. For an approved next
decision, record its activation condition, including immediate activation
where established. During staged adoption, identify the effective decision
per consumer. Update canonical records, navigation and causal consumers within
the agreed transition. Record actual implementation and proof separately.
```

**Пропозиція** · 289 символів · −23,3%

```markdown
Keep proposals provisional until approved. Record activation conditions, including immediate effect. Track effective decisions per consumer during rollout. Update canonical records, navigation and affected consumers within the agreed transition. Record implementation and proof separately.
```

## Integrations

<a id="r21"></a>

### 21 · [`integrations.md`](../../../../skills/engineering-compass/rules/integrations.md#L1)

**Інкапсулюй механіку провайдера в адаптері.**

Обсяг файла після точкових замін — 2 123 → 1 924 символів. Скорочення у файлі — 9,4%, у вибраних уривках — 33,0%.

#### Adapter boundary · рядки 3–5

Локалізувати механіку провайдера в адаптері. Додатково вказати, хто відповідає за невизначений результат.

**Оригінал** · 217 символів

```text
Own the consumer's requirements at its boundary and the provider mechanics
at their adapter. Define external guarantees in terms of outcomes the owning
contract can establish, including responsibility for uncertainty.
```

**Пропозиція** · 161 символів · −25,8%

```markdown
Specify consumer requirements at the boundary. Encapsulate provider mechanics in adapters. Limit guarantees to provable outcomes. Assign uncertainty to an owner.
```

#### Decision routing · рядки 10–14

Стиснути вибір за предметом поточного рішення. Невирішені питання провайдера залишаються передумовами разом з доказами.

**Оригінал** · 386 символів

```text
For an architecture plan, select detail for the integration guarantees the
current design must settle. Record remaining provider decisions and their proof
as prerequisites. For example, uncertainty after a write selects Effects, and
conditional replay selects Retries. Select provider representation, failure
mapping, or diagnostic delivery rules when that decision is part of the plan.
```

**Пропозиція** · 243 символів · −37,0%

```markdown
Select owners for current design decisions. Defer unresolved provider choices with proof prerequisites. Route uncertain writes to Effects and conditional replay to Retries. Select representations, failure mapping and diagnostics when in scope.
```

<a id="r22"></a>

### 22 · [`integrations/batch-processing.md`](../../../../skills/engineering-compass/rules/integrations/batch-processing.md#L1)

**Корелюй один підсумковий результат із кожним входом.**

Обсяг файла після точкових замін — 955 → 861 символів. Скорочення у файлі — 9,8%, у вибраних уривках — 22,7%.

#### Outcome correlation · рядки 7–12

Одна відповідь на вхід попри повтори. Зберегти невизначеність коміту та незалежні умови компенсації.

**Оригінал** · 414 символів

```text
Decide the group guarantee before execution. **Invariant:** each correlated
final outcome retains confirmed effects, failure meaning, and uncertainty.
Repeats do not multiply final outcomes. Do not retry confirmed successes because
siblings fail. Compensation has its own accepted effect, conditions, and
failures. An unconfirmed shared commit stays unknown. No automatic rollback,
saga, or resumption API follows.
```

**Пропозиція** · 320 символів · −22,7%

```markdown
Choose group semantics first. **Invariant:** preserve effect, failure and uncertainty in one final outcome per input across retries. Never retry confirmed successes for sibling failures. Specify compensation’s own effect, conditions and failures. Keep unconfirmed commits unknown. Assume no rollback, saga or resume API.
```

<a id="r23"></a>

### 23 · [`integrations/boundaries.md`](../../../../skills/engineering-compass/rules/integrations/boundaries.md#L1)

**Простеж визначення, підключення й виконання політики.**

Обсяг файла після точкових замін — 1 077 → 940 символів. Скорочення у файлі — 12,7%, у вибраних уривках — 33,9%.

#### Dependency wiring · рядки 13–18

Простежити політику, підключення й виконання окремо, навіть якщо їх реалізує той самий модуль.

**Оригінал** · 404 символів

```text
When mapping ownership, start with the capability the consumer defines
and the outcome it needs. Trace which owner sets each policy, who wires
it and which mechanism enforces it, even when one module has several roles.
Classify any code ownership, dependency direction, or composition affected by
an adapter seam. Identify resource ownership when the boundary acquires,
receives, or transfers a resource.
```

**Пропозиція** · 267 символів · −33,9%

```markdown
Start from the consumer’s capability and outcome. Trace policy ownership, wiring and enforcement even within one module. Classify adapter impacts on code ownership, dependency direction and composition. Identify the resource owner on acquisition, receipt or transfer.
```

<a id="r24"></a>

### 24 · [`integrations/diagnostics.md`](../../../../skills/engineering-compass/rules/integrations/diagnostics.md#L1)

**Звір невідомий результат із власником початкової спроби.**

Обсяг файла після точкових замін — 769 → 608 символів. Скорочення у файлі — 20,9%, у вибраних уривках — 29,4%.

#### Receipt · reconciliation · рядки 7–13

Класифікувати запис за обіцянкою контракту. Не перетворити закінчення бюджету на подію підтвердженої помилки.

**Оригінал** · 547 символів

```text
A contractual receipt or write is not passive merely because it is named
a log. When projecting retry events, keep budget end separate from the
confirmed effect. An unknown result is open for reconciliation of that
attempt and does not increment confirmed failures. Use the effect owner's
confirmed result once. A user-facing delay can cross its own alert threshold. **Default:** use sufficient
existing facilities for transport, with the narrow event owner defining content.
No raw duplicate logging or obligatory logging/queue framework follows.
```

**Пропозиція** · 386 символів · −29,4%

```markdown
Treat contractual log receipts and writes as effects. Separate retry exhaustion from effect confirmation. Reconcile unknown attempts without counting failures. Count the owner’s confirmation once. Assess user delay against its own alert threshold. **Default:** reuse adequate transport. Define content at the event owner. Avoid duplicate raw logs. Require no logging or queue framework.
```

<a id="r25"></a>

### 25 · [`integrations/effects.md`](../../../../skills/engineering-compass/rules/integrations/effects.md#L1)

**Перевіряй передумову атомарно із записом у провайдера.**

Обсяг файла після точкових замін — 1 453 → 1 221 символів. Скорочення у файлі — 16,0%, у вибраних уривках — 35,2%.

#### Conditional write · optimistic concurrency · рядки 15–23

Перевірити передумову разом із записом у провайдера. Адаптер передає умову та розпізнає три результати. CAS не є єдиним способом.

**Оригінал** · 659 символів

```text
When promising atomic state or dealing with concurrent writers, classify
staging, commit, and conflict semantics.
For concurrent external writers the provider must enforce the base revision or
precondition atomically with the write at its owning boundary. The adapter must pass the
required condition and distinguish the resulting owned state, conflict and
unknown effect. Read-then-unconditional-write is insufficient.
Continuation after conflict must be supported by the contract and reevaluate
the original intent. Do not invent merge behavior. Sequential external actions
do not become one transaction; compensation/rollback needs its own actual contract.
```

**Пропозиція** · 427 символів · −35,2%

```markdown
For atomic state or concurrent writers, classify staging, commit and conflicts. With concurrent writers, pass the base revision or precondition through the adapter. Enforce it atomically at provider write time. Distinguish owned state, conflict and unknown effect. Resume conflicts only as contracted. Reevaluate intent. Invent no merge. Treat sequential actions separately. Require explicit compensation or rollback contracts.
```

<a id="r26"></a>

### 26 · [`integrations/failures.md`](../../../../skills/engineering-compass/rules/integrations/failures.md#L1)

**Перетворюй лише відомі помилки на межі зовнішнього виклику.**

Обсяг файла після точкових замін — 673 → 553 символів. Скорочення у файлі — 17,8%, у вибраних уривках — 27,4%.

#### Exception mapping · рядки 7–12

Звузити перехоплення до операції провайдера. Окремо лишити захист сирих даних і перевірку дефекту перетворювача.

**Оригінал** · 438 символів

```text
An SDK throwing does not determine the category. **Default:** recognize known
failures around the relevant external operation, not with a blanket catch that
disguises pipeline defects as missing/unavailable. Unknown causes remain unknown.
Public results contain safe contractual information. Keep raw provider payloads
out of public and telemetry payloads. Evidence must also distinguish a mapper
defect from an expected provider failure.
```

**Пропозиція** · 318 символів · −27,4%

```markdown
Classify independently of SDK throws. **Default:** catch known failures at the external call. Never mask pipeline defects as absence or unavailability. Preserve unknowns. Expose only safe contractual data. Exclude raw payloads from results and telemetry. Test mapper defects separately from expected provider failures.
```

<a id="r27"></a>

### 27 · [`integrations/representations.md`](../../../../skills/engineering-compass/rules/integrations/representations.md#L1)

**Перевіряй семантику даних в обох напрямах.**

Обсяг файла після точкових замін — 787 → 650 символів. Скорочення у файлі — 17,4%, у вибраних уривках — 37,7%.

#### Semantic validation · рядки 11–15

Розділити декодування і перевірку значення на обох напрямах межі.

**Оригінал** · 363 символів

```text
Classify the canonical validation, normalization, and value guarantees for
inputs and outputs that cross the boundary. Decoding, renaming, or encoding
alone does not establish semantic validity. Classify outcome semantics when
mapping invalid present data, absence, or a default.
Verify our mappings, significant acceptance/rejection cases, and output guarantees.
```

**Пропозиція** · 226 символів · −37,7%

```markdown
Identify canonical validation, normalization and value guarantees both ways. Validate semantics beyond codecs and renames. Distinguish invalid, absent and defaulted values. Verify mappings, key accept/reject cases and outputs.
```

<a id="r28"></a>

### 28 · [`integrations/resources.md`](../../../../skills/engineering-compass/rules/integrations/resources.md#L1)

**Признач власника й строк життя ресурсу.**

Обсяг файла після точкових замін — 1 788 → 1 550 символів. Скорочення у файлі — 13,3%, у вибраних уривках — 32,2%.

#### Resource lifetime · рядки 5–14

Зв’язати ресурс із часом життя й обов’язком завершення. Одержання доступу не передає власність.

**Оригінал** · 739 символів

```text
Include affected resource acquisition, ownership, borrowing, transfer, and
completion in the classification.
**Invariant:** receiving a capability alone does not transfer ownership.
**Contextual choice:** lifetime follows an operation, adapter session, or
application composition with appropriate access/state/completion guarantees.
Keep these lifetimes out of mutable global registries. Account for
composition and wiring when planning ownership of application resources. Await
promised async completion or explicitly transfer that obligation to another owner. A returned
stream/handle must remain usable under its transfer/borrowing contract. Failed
cleanup is not confirmed release; no universal cleanup API, timer, or retry is implied.
```

**Пропозиція** · 501 символів · −32,2%

```markdown
Classify acquisition, ownership, borrowing, transfer and completion.
**Invariant:** never infer ownership from access.
**Contextual choice:** scope lifetime, access, state and completion to the operation, adapter session or application. Avoid mutable global registries. Plan application wiring. Await promised completion or transfer that duty explicitly. Preserve borrowed or transferred handle/stream usability. Treat failed cleanup as unconfirmed release. Prescribe no universal API, timer or retry.
```

<a id="r29"></a>

### 29 · [`integrations/retries.md`](../../../../skills/engineering-compass/rules/integrations/retries.md#L1)

**Перевір межі ідемпотентності у провайдера.**

Обсяг файла після точкових замін — 1 100 → 899 символів. Скорочення у файлі — 18,3%, у вибраних уривках — 32,3%.

#### Idempotency scope · рядки 11–18

Вимагати гарантію від провайдера в конкретному вікні. Умовний запис може запобігти дублюванню без установлення автора зміни.

**Оригінал** · 622 символів

```text
**Invariant:** idempotency must cover the actual provider scope, lifetime, and
conditions. A field named “key” is insufficient. A conditional write can prevent
duplicates without revealing whether our prior attempt or another writer caused
a conflict. Timeout or disconnection does not prove absence. When an attempted
external effect has an unknown outcome, establish provider confirmation and
reconciliation before deciding on retry. Determine whether changes affect
supported outcomes, the Scenario or its Checks, or the evidence that proves
them. No universal key generation, units, headers, or library are prescribed.
```

**Пропозиція** · 421 символів · −32,3%

```markdown
**Invariant:** verify provider idempotency scope, lifetime and conditions beyond key presence. Distinguish duplicate prevention from writer identification on conflict. Never infer absence from timeout or disconnect. For unknown effects, establish provider confirmation and reconciliation before retry decisions. Assess impact on outcomes, Scenario, Checks and proof. Prescribe no key algorithm, units, headers or library.
```

<a id="r30"></a>

### 30 · [`integrations/verification.md`](../../../../skills/engineering-compass/rules/integrations/verification.md#L1)

**Спостерігай фактичні відправлення нижче рівня автоповторів.**

Обсяг файла після точкових замін — 1 704 → 1 455 символів. Скорочення у файлі — 14,6%, у вибраних уривках — 31,6%.

#### Transport instrumentation · рядки 17–24

Перенести точку спостереження нижче автоматичного повтору. Залишити перевірку для кожного входу у двох станах.

**Оригінал** · 548 символів

```text
When testing an uncertain write, observe physical sends below any automatic
retry. For unsafe repeats, exercise each affected entry and call the
operation owner directly while the first call is pending and again after
confirmation is lost. Check that neither path causes another send. Run
these probes against an isolated transport. Report the additional sends
for each entry and the direct owner call separately for both states.
Mark any unobserved combination as unverified. A total send count alone
cannot establish which repeats were exercised.
```

**Пропозиція** · 357 символів · −34,9%

```markdown
Observe physical sends below automatic retries on isolated transport. For unsafe replays, probe each affected entry and the operation owner directly, both in flight and after lost confirmation. Require zero additional sends per entry or owner per state. Report each count separately. Mark missing combinations unverified. Totals alone cannot prove coverage.
```

#### Negative control · рядки 26–29

Задати контрприклад із тим самим значенням від іншого автора. Перевірити обидва наслідки помилкового підтвердження.

**Оригінал** · 241 символів

```text
If the latest state could come from another writer, include a case where
that writer produces the expected value. Verify it cannot confirm the
original attempt or unlock dependent work. A missing recovery method
leaves confirmation unproved.
```

**Пропозиція** · 183 символів · −24,1%

```markdown
Where writers compete, have another writer publish the expected value. Verify it neither confirms our attempt nor unlocks dependent work. Leave confirmation unproven without recovery.
```

## Operations

<a id="r31"></a>

### 31 · [`operations.md`](../../../../skills/engineering-compass/rules/operations.md#L1)

**Спрямуй перевірку до власника відповідної гарантії.**

Обсяг файла після точкових замін — 778 → 696 символів. Скорочення у файлі — 10,5%, у вибраних уривках — 29,7%.

#### Responsibility allocation · рядки 12–15

Замість повтору owns вказати точні адресати. Не втратити розмежування між окремою подією й агрегованою метрикою.

**Оригінал** · 276 символів

```text
Release policy owns the release decision. Integration rules own the contract
of external effects and compensation. Diagnostics owns the content and
transport of individual events. Testing owns the sufficiency of the proof
method. Apply those owners when their conditions hold.
```

**Пропозиція** · 194 символів · −29,7%

```markdown
Route release decisions to Release policy, external effects and compensation to Integrations, individual event content and transport to Diagnostics, and proof adequacy to Testing, as applicable.
```

<a id="r32"></a>

### 32 · [`operations/observability.md`](../../../../skills/engineering-compass/rules/operations/observability.md#L1)

**Обмеж кардинальність метрик бюджетом часових рядів.**

Обсяг файла після точкових замін — 1 404 → 1 148 символів. Скорочення у файлі — 18,2%, у вибраних уривках — 29,4%.

#### Alert threshold · escalation · рядки 5–11

Замінити загальну вимогу до сповіщень випробуванням доставки. Зберегти негативні контролі й умовну ескалацію.

**Оригінал** · 546 символів

```text
**Default:** page for a sustained user symptom or predictable material impact
that calls for immediate action. Set the scope, threshold, duration, intended
receiver and delivery window. Define the behavior for sparse or missing data
when it changes the decision. Give the receiver the first check and escalation
path. Observe a test crossing the threshold reach the receiver in time. Use a
short spike, blocked route and late delivery to distinguish threshold behavior
from timely receipt. Exercise escalation without acknowledgement if promised.
```

**Пропозиція** · 378 символів · −30,8%

```markdown
**Default:** page only for sustained user symptoms or predictable material impact requiring immediate action. Specify scope, threshold, duration, recipient, delivery window and relevant sparse/missing-data policy. Provide first check and escalation path. Test timely receipt on breach against spikes, blocked routes and late delivery. Test unacknowledged escalation if promised.
```

#### Cardinality budget · рядки 19–23

Назвати обмеження кардинальності прямо. Ідентифікатор запиту слугує кореляції в логах і трасах.

**Оригінал** · 325 символів

```text
**Default:** keep metric dimensions bounded and useful for the required
operating questions. Agree the series budget, time window and owner. Prefer
dimensions such as a route template, status class or known provider. Use request
identifiers for correlation in logs or traces. Observe a distribution when
tail latency matters.
```

**Пропозиція** · 237 символів · −27,1%

```markdown
**Default:** bound metric cardinality by operational need. Agree on series budget, window and owner. Prefer route templates, status classes or known providers. Correlate request IDs in logs/traces. Measure distributions for tail latency.
```

<a id="r33"></a>

### 33 · [`operations/recovery.md`](../../../../skills/engineering-compass/rules/operations/recovery.md#L1)

**Відрепетируй відкат і виміряй час відновлення.**

Обсяг файла після точкових замін — 1 166 → 1 057 символів. Скорочення у файлі — 9,3%, у вибраних уривках — 24,3%.

#### Rollback rehearsal · рядки 3–8

Стиснути до репетиції відновлення з двома окремими вимірами — час і допустима втрата даних. Не вимагати знімків завжди.

**Оригінал** · 448 символів

```text
**Invariant:** establish the path a risky release actually relies on. Identify
the trigger, target version or state, affected resources, candidate writes and
external effects. For rollback, rehearse in a suitable environment and observe
critical behavior and signals after restoring the target. Measure elapsed
time against the agreed recovery limit. For snapshot-based recovery, establish
the permitted and observed boundary of loss since capture.
```

**Пропозиція** · 339 символів · −24,3%

```markdown
**Invariant:** identify the risky release’s actual recovery path, trigger, target, resources, writes and external effects. Rehearse rollback in a suitable environment. Verify restored critical behavior and signals. Compare elapsed time with the agreed recovery limit. For snapshots, compare observed loss since capture with permitted loss.
```

## Product

<a id="r34"></a>

### 34 · [`product.md`](../../../../skills/engineering-compass/rules/product.md#L1)

**Простеж погоджену вимогу до механізму й доказу.**

Обсяг файла після точкових замін — 762 → 716 символів. Скорочення у файлі — 6,0%, у вибраних уривках — 35,1%.

#### Traceability · рядки 3–4

Виразити простежуваність дією з явним початком і кінцем ланцюжка.

**Оригінал** · 131 символів

```text
Start from intended outcomes and their consumers. Keep accepted meaning,
its mechanism, and evidence about the candidate traceable.
```

**Пропозиція** · 85 символів · −35,1%

```markdown
Start with consumer outcomes. Trace accepted intent to mechanism and candidate proof.
```

<a id="r35"></a>

### 35 · [`product/review-and-approval.md`](../../../../skills/engineering-compass/rules/product/review-and-approval.md#L1)

**Прив’яжи погодження до конкретної ревізії та сфери дії.**

Обсяг файла після точкових замін — 7 212 → 6 577 символів. Скорочення у файлі — 8,8%, у вибраних уривках — 33,5%.

#### Review prerequisites · рядки 35–38

Розрізнити право почати перевірку і право затвердити результат. Знахідка не скасовує виконаних передумов.

**Оригінал** · 301 символів

```text
Report cross-cutting review readiness and combined approval separately.
Once both current bases are approved, acknowledge that entry to cross-cutting
review is satisfied even when its assessment identifies a material finding.
An unresolved material finding blocks combined approval and dependent work.
```

**Пропозиція** · 206 символів · −31,6%

```markdown
Report readiness for cross-cutting review once both current bases are approved, even with material findings. Report combined approval separately. Block it and dependent work on unresolved material findings.
```

#### Independent review · рядки 49–60

Стиснути перелік умов незалежності. Зберегти повний склад на перевірці синтезу, відсутність співавторів і можливість продовжувати незалежну роботу.

**Оригінал** · 856 символів

```text
**Invariant:** an applicable independent review requires at least two eligible
reviewers in separate contexts for the same candidate and basis. Require
the full specified complement for each assessment, including verification
of the synthesis, even when more than two are required. Reviewers
are distinct from each other and from its authors, including co-authors of
the exact subject. Each receives the complete current candidate, known
uncertainties, applicable requirements and access to canonical facts.
Pre-implementation review distinguishes planned evidence from actual
evidence. Review findings and proof limits carry through a checked synthesis.
When a required branch is unavailable, its transferable packet keeps the
review outstanding while independent authorized work may continue. An
author's analysis can supply evidence for those reviewers.
```

**Пропозиція** · 476 символів · −44,4%

```markdown
**Invariant:** staff each assessment, including synthesis verification, with the full panel of distinct eligible nonauthors (minimum two) in separate contexts. Supply each the same complete candidate, basis, requirements, uncertainties and canonical access. Separate planned from actual proof. Preserve findings and proof limits through checked synthesis. For unavailable branches, prepare a handoff and keep review open. Allow authorized independent work and author evidence.
```

#### Approval scope · invalidation · рядки 85–94

Прив’язати чинність до ревізії та сфери дії. Не анулювати все через локальну редакцію й не переносити вибір напряму на затвердження плану.

**Оригінал** · 736 символів

```text
**Invariant:** approval belongs to the complete independently reviewed
revision and to its stated scope. A choice of direction authorizes that
revision work and leaves approval of the complete revised plan open.
Material changes to problem, scope, responsibility, significant dependency,
contract, guarantee, lifecycle, consequence or evidence invalidate their
dependent results. The earliest affected basis must be current before
dependent work, review and approval. Reuse unchanged decisions, approvals
and evidence. Compare actual changes with the approved basis to distinguish
correction, approved conditional branch and invalidation. A wording correction
or internal detail inside supported guarantees preserves matching approvals.
```

**Пропозиція** · 576 символів · −21,7%

```markdown
**Invariant:** bind approval to the complete independently reviewed revision and scope. Treat direction choices as permission to revise only. Invalidate results dependent on material changes in problem, scope, responsibility, significant dependencies, contract, guarantee, lifecycle, impact or evidence. Refresh the earliest affected basis before dependent work, review or approval. Reuse unaffected decisions, approvals and proof. Classify deltas as corrections, approved branches or invalidations. Retain matching approvals for wording or internal changes within guarantees.
```

<a id="r36"></a>

### 36 · [`product/supported-contracts.md`](../../../../skills/engineering-compass/rules/product/supported-contracts.md#L1)

**Визнач межу підтримки й мігруй споживачів.**

Обсяг файла після точкових замін — 3 390 → 3 058 символів. Скорочення у файлі — 9,8%, у вибраних уривках — 33,2%.

#### API surface · рядки 5–10

Визначати підтримку за фактичним контрактом споживача. Внутрішній пакет теж може бути постачальником.

**Оригінал** · 452 символів

```text
**Invariant:** identify consumers and the boundary providing a supported
capability. Publication and human users do not define it: a private workspace
package can support other packages. Local exports are not automatically public;
actual external usage and accidental exposure need investigation. Distinguish
current, concretely planned and illustrative consumers. Planned capability may
have zero current consumers; exposure still needs justification.
```

**Пропозиція** · 299 символів · −33,8%

```markdown
**Invariant:** identify each supported boundary and its current, planned or illustrative consumers, including private packages. Investigate external use and accidental exposure. Infer no support from publication, human users or local exports alone. Justify exposure even with zero current consumers.
```

#### Consumer migration · рядки 45–51

Замінити опис міграції діями для доступних і зовнішніх споживачів. Відсутність локальних посилань нічого не доводить про зовнішні.

**Оригінал** · 549 символів

```text
For migrations identify usage/data, accessible changes, unknown consequences and
transition conditions. No local reference is not proof of no external consumer.
An open audience uses supported patterns and explicit verification limits rather
than an invented exhaustive census. Move accessible consumers to the target and
remove superseded forms. For work outside access, identify action, owner, order
and confirmation. Data migration can replace an old contract; removing
compatibility does not permit data loss or changing already issued meanings.
```

**Пропозиція** · 370 символів · −32,6%

```markdown
Map usage, data, feasible changes, unknowns and cutover conditions. Check external consumers beyond local references. For open audiences, state supported patterns and proof limits. Migrate reachable consumers and retire old forms. For external work, name action, owner, order and confirmation. Allow contract replacement via migration. Preserve data and issued meanings.
```

## Refactoring

<a id="r37"></a>

### 37 · [`refactoring.md`](../../../../skills/engineering-compass/rules/refactoring.md#L1)

**Простеж наслідки до межі погодженого рефакторингу.**

Обсяг файла після точкових замін — 475 → 412 символів. Скорочення у файлі — 13,3%, у вибраних уривках — 36,6%.

#### Impact analysis · рядки 3–5

Окреслити межу обходу залежностей і предмет збереження. Структурна зміна може стосуватися також документації.

**Оригінал** · 172 символів

```text
Structural refactoring preserves identified guarantees or meaning. Trace the
affected responsibilities and consumers from the starting entity through the
approved boundary.
```

**Пропозиція** · 109 символів · −36,6%

```markdown
Preserve guarantees or meaning. Trace affected owners and consumers from the target through the agreed scope.
```

<a id="r38"></a>

### 38 · [`refactoring/preservation.md`](../../../../skills/engineering-compass/rules/refactoring/preservation.md#L1)

**Звір гарантії з погодженою базовою версією.**

Обсяг файла після точкових замін — 4 173 → 3 736 символів. Скорочення у файлі — 10,5%, у вибраних уривках — 31,1%.

#### Baseline comparison · рядки 5–10

Замінити повтори establish перевіркою відхилень від погодженої бази. Виправлення розбіжності потребує окремого визначення меж.

**Оригінал** · 454 символів

```text
**Invariant:** before editing, establish the problem, affected consumers, and
the guarantees or meaning to preserve from their canonical owners. Compare
the current implementation or text with the accepted baseline. When they
differ, establish the preservation target and explicitly resolve whether a
correction is in scope. Resolve unknown contract meaning or ownership before
dependent work. Scale the investigation to the uncertainty and consequences.
```

**Пропозиція** · 314 символів · −30,8%

```markdown
**Invariant:** before editing, identify the problem, consumers and canonical guarantees or meaning. Compare code or text against the accepted baseline. On divergence, specify what to preserve and whether to correct. Resolve contract or ownership gaps before dependent work. Scale inquiry to uncertainty and impact.
```

#### Upward impact analysis · рядки 20–26

Простежити причину від файла до модуля й пакета. Перехід за межу редагування потребує погодження.

**Оригінал** · 472 символів

```text
**Invariant:** during planning, trace the starting entity through its enclosing
responsibilities to locate the cause and clarify the operator's intent. For a
file, assess its module and package. Follow semantic ownership through
classification directories and account for affected consumers across boundaries.
When a change to an enclosing responsibility would better address the cause,
propose it with its consequences and agree on the broader boundary before
editing it.
```

**Пропозиція** · 315 символів · −33,3%

```markdown
**Invariant:** trace enclosing owners during planning to locate the cause and clarify intent. From a file, inspect its module and package. Traverse classification directories to semantic owners and affected consumers. If broader changes address the cause better, present consequences and agree scope before editing.
```

#### Evidence provenance · рядки 73–79

Стиснути вимоги до походження доказу зі збереженням статусу, одиниць та меж висновку. Це правило застосовне до самої компресії.

**Оригінал** · 481 символів

```text
- For edited evidence, compare the meaning with the original and its source.
  Preserve revision, environment, metric identity, quantity and units or
  their established equivalent, conditions, scope, references, and whether
  the claim was observed, planned or still open.
  For example, a staging measurement at one revision stays limited to that
  revision and environment after shortening the report. Establish separate
  authority for a correction if the original differs from the source.
```

**Пропозиція** · 341 символів · −29,1%

```markdown
- Reconcile edited evidence with the original and source. Preserve meaning, revision, environment, metric, equivalent quantity and units, conditions, scope, references and status (observed, planned, open). Keep staging results bound to their revision and environment after compression. Obtain separate authority to correct source mismatches.
```

## Terminology

<a id="r39"></a>

### 39 · [`terminology.md`](../../../../skills/engineering-compass/rules/terminology.md#L1)

**Використовуй один термін для одного поняття.**

Обсяг файла після точкових замін — 761 → 559 символів. Скорочення у файлі — 26,5%, у вибраних уривках — 34,2%.

#### Canonical terminology · рядки 3–6

Уніфікувати термін у всіх представленнях. Зберегти джерело визначення, сферу дії й умову для уточнювача.

**Оригінал** · 282 символів

```text
**Invariant:** use one term per concept when choosing semantic names and
explaining accepted contracts. Establish the concept, responsibility and scope
from its canonical owner. Keep names and explanations consistent across
representations. A qualifier expresses a real distinction.
```

**Пропозиція** · 176 символів · −37,6%

```markdown
**Invariant:** use one term per concept across names, explanations and representations. Derive meaning, role and scope from the canonical owner. Qualify only real distinctions.
```

#### Vocabulary mapping · рядки 8–11

Використати явне зіставлення словників. Не втратити вимоги до скорочень та обґрунтування винятків.

**Оригінал** · 309 символів

```text
**Default:** preserve external vocabulary and make its mapping to the agreed
terms explicit where they differ. Use established abbreviations with unambiguous meaning in their scope and
avoid homemade durable abbreviations. Establish
the rationale for a local or external exception where it will be understood.
```

**Пропозиція** · 213 символів · −31,1%

```markdown
**Default:** retain external terms. Map differences explicitly. Use established, locally unambiguous abbreviations. Avoid lasting ad hoc abbreviations. Explain local or external exceptions where readers need them.
```

## Testing

<a id="r40"></a>

### 40 · [`testing.md`](../../../../skills/engineering-compass/rules/testing.md#L1)

**Визнач, який дефект має виявляти перевірка.**

Обсяг файла після точкових замін — 4 789 → 4 671 символів. Скорочення у файлі — 2,5%, у вибраних уривках — 28,5%.

#### Fault detection · рядки 3–4

Прив’язати доказ до конкретного дефекту та вказати межі доказу. Кількість тестів цього не встановлює.

**Оригінал** · 141 символів

```text
Plan sufficient evidence and its limits around the guarantee and the defect
it distinguishes. Test counts alone cannot establish sufficiency.
```

**Пропозиція** · 97 символів · −31,2%

```markdown
Plan proof by guarantee and detectable defect. State limits. Never infer sufficiency from counts.
```

#### Proof planning · рядки 12–15

Назвати три тригери для вибору правила. Відрізнити поточні рішення від майбутнього написання тестів.

**Оригінал** · 273 символів

```text
When a plan needs the observation, production boundary or environment for a
guarantee, use Proof and environments. Select other routes when their decisions
are part of the current work. Carry later Test authoring and evidence maintenance
as named prerequisites in the plan.
```

**Пропозиція** · 199 символів · −27,1%

```markdown
Use Proof and environments to plan observations, production boundaries or environments. Select other owners for current decisions. List later Test authoring and evidence maintenance as prerequisites.
```

<a id="r41"></a>

### 41 · [`testing/budgets.md`](../../../../skills/engineering-compass/rules/testing/budgets.md#L1)

**Перевір і достав той самий артефакт.**

Обсяг файла після точкових замін — 977 → 857 символів. Скорочення у файлі — 12,3%, у вибраних уривках — 23,4%.

#### Artifact promotion · рядки 3–8

Зв’язати вимір і доставку з тим самим кандидатом. Послідовність дій не вимагає чотирьох скриптів.

**Оригінал** · 513 символів

```text
**Invariant:** accepted product budgets need reproducible automated evidence. For a
candidate being delivered/published: build/pack, measure under the agreed method and
environment, compare with the independently agreed threshold, deliver that candidate.
These are execution dependencies, not four mandatory scripts. Development diagnostics
do not activate delivery. `[b]` proves a production operation with representative
controlled input; artifact budgets may be Verification. Threshold-free work is diagnostic.
```

**Пропозиція** · 393 символів · −23,4%

```markdown
**Invariant:** automate reproducible budget checks. For delivery, build/pack, measure as agreed, compare against the independently agreed threshold, then ship that exact candidate. Enforce order, not script count. Keep diagnostics outside delivery. Use `[b]` for production operations with controlled representative inputs. Allow artifact Verification. Treat threshold-free runs as diagnostic.
```

<a id="r42"></a>

### 42 · [`testing/case-declarations.md`](../../../../skills/engineering-compass/rules/testing/case-declarations.md#L1)

**Генеруй входи в межах явно заданих обмежень.**

Обсяг файла після точкових замін — 1 435 → 1 336 символів. Скорочення у файлі — 6,9%, у вибраних уривках — 22,4%.

#### Bounded generation · рядки 14–18

Обмежити генерацію прибиранням доведеного дублювання. Відтворюваність генератора не робить його джерелом очікувань.

**Оригінал** · 441 символів

```text
**Contextual choice:** bounded generation removes demonstrated boilerplate under authored
constraints, without discovering guarantees or deriving expectations from the subject.
Prefer explicit data/narrow builders. Extract Case constraints; materialize execution
outside Cases. Seeds are deterministic/isolated; failures expose needed reproduction
data without dumping every run. Generator dependencies need their own justification/approval.
```

**Пропозиція** · 342 символів · −22,4%

```markdown
**Contextual choice:** generate only repetitive inputs under authored Case constraints. Keep guarantees and expectations independent. Prefer explicit data or narrow builders. Materialize outside Cases. Isolate deterministic seeds. Expose replay data on failure without dumping every run. Justify and approve generator dependencies separately.
```

<a id="r43"></a>

### 43 · [`testing/cases.md`](../../../../skills/engineering-compass/rules/testing/cases.md#L1)

**Ізолюй змінні дані кожного запуску.**

Обсяг файла після точкових замін — 1 109 → 1 051 символів. Скорочення у файлі — 5,2%, у вибраних уривках — 25,2%.

#### Per-test isolation · рядки 13–15

Прив’язати мутабельні ресурси до виконання. Захист вкладених даних не вимагає безумовного копіювання.

**Оригінал** · 230 символів

```text
**Invariant:** executions cannot mutate shared Cases, including nested data. Allocate
mutable buffers/handles/stub state per execution. `readonly` does not prove isolation;
ownership can suffice without universal copying/freezing.
```

**Пропозиція** · 172 символів · −25,2%

```markdown
**Invariant:** isolate mutable buffers, handles and stubs per run. Preserve shared Cases recursively. Verify ownership beyond `readonly`. Avoid blanket copying or freezing.
```

<a id="r44"></a>

### 44 · [`testing/declaration-discovery.md`](../../../../skills/engineering-compass/rules/testing/declaration-discovery.md#L1)

**Звір декларації тестів із фактично виявленим набором.**

Обсяг файла після точкових замін — 2 459 → 2 177 символів. Скорочення у файлі — 11,5%, у вибраних уривках — 33,4%.

#### Native test discovery · рядки 31–39

Стиснути правила відновлення адреси та виявлення пропущених декларацій. Зберегти посилання на власника ідентичності.

**Оригінал** · 845 символів

```text
**Invariant:** each visible Test exposes or permits recovery of type, full Check
reference, claim and declaration file; distinguish multiple implementations/environments.
Use available line numbers, never as identity. Use the native hierarchy or declaration source for grouping evidence. Apply
[Test identity](identity.md) to recover the reference and find the canonical
definition. Native projects, modules and suites do not necessarily correspond
to authored groups; flattened names and folders alone cannot supply them. Collection proves discovery, not behavior or gap absence. Determine
included declaration states; source/native reporting must account for pending/skipped
declarations omitted by collection before claiming a complete inventory. Automation
needs an observed gap; no mandatory parser/reporter/registry/index/metadata follows.
```

**Пропозиція** · 563 символів · −33,4%

```markdown
**Invariant:** recover Test type, full Check reference, claim and file. Distinguish implementations and environments. Use line numbers only as locators. Derive groups from native hierarchy or source via [Test identity](identity.md). Never infer authored groups from projects, suites, modules, flattened names or folders alone. Limit collection claims to discovery. Reconcile omitted pending/skipped declarations against source or native reports before claiming completeness. Automate only observed gaps. Prescribe no parser, reporter, registry, index or metadata.
```

<a id="r45"></a>

### 45 · [`testing/declarations-artifacts.md`](../../../../skills/engineering-compass/rules/testing/declarations-artifacts.md#L1)

**Перевір негативний випадок зі знятим обмеженням типу.**

Обсяг файла після точкових замін — 1 469 → 1 210 символів. Скорочення у файлі — 17,6%, у вибраних уривках — 35,6%.

#### Negative compilation test · рядки 15–23

Перевірити негативний випадок і після зняття обмеження. Помилка пошуку імпорту не доводить, що діє обмеження типів.

**Оригінал** · 727 символів

```text
TypeScript, generics, branding, public APIs and `.d.ts` alone are insufficient; one
justified case authorizes no suite. Positive/negative cases exercise the guarantee
without `any`/casts bypassing it; negatives fail for the intended restriction, not
broken imports, and detect its removal. Use the [packed candidate and supported entry](../tooling/entries-delivery.md)
for a delivered type guarantee. Exercise its declarations through the
consumer-facing specifier. An alias or failed resolution leaves the
restriction unproved; demonstrate that the valid case passes and that removal
of the restriction allows the intended negative case to pass. Ordinary
required-file and type-link inspection establishes a separate property.
```

**Пропозиція** · 468 символів · −35,6%

```markdown
Never infer a suite from one case, TS, generics, brands, public APIs or `.d.ts`. Exercise positive and negative cases without `any` or casts. For delivery, import the [packed candidate and supported entry](../tooling/entries-delivery.md) through its consumer specifier. Exclude aliases and resolution failures. Verify the positive compiles and the negative fails specifically on the restriction, then compiles without it. Check file presence and type links separately.
```

<a id="r46"></a>

### 46 · [`testing/identity.md`](../../../../skills/engineering-compass/rules/testing/identity.md#L1)

**Віднови повну адресу Check із категорії та локального ID.**

Обсяг файла після точкових замін — 2 437 → 2 237 символів. Скорочення у файлі — 8,2%, у вибраних уривках — 34,3%.

#### Qualified identifier · рядки 41–48

Замінити повтори алгоритмом відновлення адреси за найближчою групою з ID. Не додавати проміжні стани.

**Оригінал** · 583 символів

```text
Grouped Tests use local `check-id`; the nearest ID-bearing `describe` supplies its
category. Scenarios require `describe`; nested Scenario groups only combine child Checks
and reflect the documented tree. Outer IDs name ancestors. Use the category
address defined by Behavior, without inserting intermediate State IDs. Titles
own references. Recover a full reference by combining the category from the
nearest applicable ID-bearing group with the local Check ID, or read the
complete address from an independent declaration. Native hierarchy or source
supplies the grouping evidence.
```

**Пропозиція** · 383 символів · −34,3%

```markdown
Keep references in titles. For grouped Tests, combine the nearest ID-bearing `describe` category with local `check-id`. For independent Tests, read the full address. Require `describe` for Scenarios. Nest only child Checks per documented tree. Treat outer IDs as ancestors. Use Behavior’s category address without intermediate State IDs. Verify groups via native hierarchy or source.
```

<a id="r47"></a>

### 47 · [`testing/lifecycle.md`](../../../../skills/engineering-compass/rules/testing/lifecycle.md#L1)

**Збережи виявлення регресії під час заміни доказів.**

Обсяг файла після точкових замін — 2 223 → 2 064 символів. Скорочення у файлі — 7,2%, у вибраних уривках — 21,8%.

#### Evidence gaps · рядки 15–18

Показати дві допустимі дії закриття прогалини й зберегти п’ять окремих статусів виконання.

**Оригінал** · 344 символів

```text
Omission, empty bodies, collection and passing subsets do not close gaps. Execute proof
or accept a requirement change, not deletion/exclusion/skip. Report passed, failed,
pending, skipped and unexecuted separately, even for one Check. Stale models, defects,
missing proof and unknown results differ. No status MD/coverage registry is required.
```

**Пропозиція** · 289 символів · −16,0%

```markdown
Close gaps only by execution or agreed requirement changes. Reject omissions, empty bodies, collection, skips or green subsets as proof. Report passes, failures, pending, skipped and unexecuted per Check. Separate stale models, defects, gaps and unknowns. Require no status MD or registry.
```

#### Regression sensitivity · рядки 28–32

Вимагати збереження здатності виявляти регресію навіть за однакового ID. Розмежувати зміну поведінки й косметичне редагування тесту.

**Оригінал** · 384 символів

```text
A replacement preserves every relevant guarantee, condition, environment and
distinguishing regression. Equal IDs, counts and green runs do not establish
that property alone. Reconcile declarations, Cases, preparation, observations,
environments and layout with the canonical model. Changed behavior needs its
target Markdown before implementation; a cosmetic Test change can keep it.
```

**Пропозиція** · 280 символів · −27,1%

```markdown
Preserve guarantees, conditions, environments and regression detection beyond IDs, counts and green runs. Align declarations, Cases, setup, observations, environments and layout with the model. Update target MD before changing behavior. Allow unchanged MD for cosmetic Test edits.
```

<a id="r48"></a>

### 48 · [`testing/proof-environments.md`](../../../../skills/engineering-compass/rules/testing/proof-environments.md#L1)

**Визнач очікувані результати незалежно від реалізації.**

Обсяг файла після точкових замін — 5 337 → 4 913 символів. Скорочення у файлі — 7,9%, у вибраних уривках — 28,9%.

#### Independent oracle · рядки 33–38

Розрізнити класифікацію фактичних даних і незалежні очікування. Зберегти три межі доказовості.

**Оригінал** · 508 символів

```text
**Invariant:** author expected values, relations and thresholds independently of the
subject's algorithm, serializer or predicate. An oracle repeating business logic needs
authored cases/Vectors or a justified independent property. Public semantic guards
can classify actual data; expectations remain independent. Test a guard itself with
independent positive and negative expectations. Private tags are not semantic
observations; round trips do not prove canonical bytes; overwriting output is not approval.
```

**Пропозиція** · 355 символів · −30,1%

```markdown
**Invariant:** derive expected values, relations and thresholds independently. Back duplicated logic with authored cases/Vectors or a justified independent property. Use public guards to classify actuals. Test guards with independent positive and negative cases. Reject private tags as semantic proof, round trips as byte proof and overwrites as approval.
```

#### Reproducibility · рядки 72–79

Явно вказати одиницю порівняння та спільний знаменник. Приклад зберегти як тест, що розрізняє дві метрики.

**Оригінал** · 590 символів

```text
For a claim about reproducibility of an agent workflow, use fresh sessions
with the same skill revision, scenarios, model, permissions and settings.
Use independent criteria and retain each attempt. Apply any technical rerun
rule fixed before execution. Across complete groups, report the fraction
with any success and the fraction with success on every attempt, using the
same denominator. For example, success patterns `+++`, `+-+` and `-+-`
give 3/3 for any success and 1/3 for all three. Identify incomplete groups,
technical failures and limited traces separately from failed behavior.
```

**Пропозиція** · 409 символів · −30,7%

```markdown
For agent reproducibility, run fresh sessions with fixed skill revision, scenarios, model, permissions and settings. Use independent criteria. Retain every attempt. Apply predefined technical rerun rules. Over the same complete groups report any-success and all-success fractions (`+++`, `+-+`, `-+-` give 3/3 and 1/3). Separate incomplete groups, technical failures and trace limits from behavioral failures.
```

#### Falsification · рядки 83–87

Стиснути перелік для кожної гарантії. Підготовка плану сама собою не створює доказу або дозволу на виконання.

**Оригінал** · 367 символів

```text
For each material guarantee in a standalone or integrated plan identify
the subject and scope, a distinguishing defect, method, success and failure
observations, environment and boundary, evidence owner, prerequisites
and gaps. Separate feasible checks from deferred conditions. Planning alone
neither authorizes execution nor establishes that the observations exist.
```

**Пропозиція** · 277 символів · −24,5%

```markdown
For each material guarantee, specify subject, scope, detectable defect, method, pass/fail observations, boundary, environment, evidence owner, prerequisites and gaps. Separate feasible checks from deferred ones. Infer neither execution authority nor existing proof from a plan.
```

<a id="r49"></a>

### 49 · [`testing/representations.md`](../../../../skills/engineering-compass/rules/testing/representations.md#L1)

**Оголоси вектори явно й завантаж їх у відповідних тестах.**

Обсяг файла після точкових замін — 1 339 → 1 204 символів. Скорочення у файлі — 10,1%, у вибраних уривках — 27,2%.

#### Test vectors · рядки 15–20

Сконцентрувати правила на явній реєстрації векторів і відповідальності завантажувача. Зберегти байтові гарантії.

**Оригінал** · 497 символів

```text
These name roles, not required extensions. Preserve contractual representation: parsed
JSON proves no original bytes. Prefer small direct loading; format-owned Loaders need
real layout/encoding/diagnostic rules and never execute, assert, register or update
expectations. Author the vector list explicitly, not by glob. Load within its Test for
correct failure identity. Each vector/operation is a Test. Encoder/parser evidence is
distinct from round trips. Native output needs no permanent bundle.
```

**Пропозиція** · 362 символів · −27,2%

```markdown
Treat paths as roles. Verify exact bytes beyond parsed JSON. Prefer direct loading. Scope Loaders to format-specific layout, encoding or diagnostics. Exclude execution, assertions, registration and updates. List vectors explicitly. Load each in its own Test per operation for failure attribution. Separate codec and round-trip proof. Require no permanent bundle.
```

<a id="r50"></a>

### 50 · [`testing/resources.md`](../../../../skills/engineering-compass/rules/testing/resources.md#L1)

**Закріпи життєвий цикл ресурсів за власником.**

Обсяг файла після точкових замін — 1 333 → 1 236 символів. Скорочення у файлі — 7,3%, у вибраних уривках — 16,0%.

#### Fixture lifecycle · рядки 3–9

Розвести ролі адаптера і ресурсу. Зберегти заборону покладатися на очищення після тесту за паралельного виконання.

**Оригінал** · 606 символів

```text
**Default:** keep simple inputs/dependencies local; fixtures need a lifecycle, isolation,
readiness or boundary responsibility. Use native runner adapters for injection/scope/order/
cleanup; resources stay runner-independent. Construct subjects explicitly in Tests or
composers, not hidden in fixtures. **Invariant:** own completion from creation, including
partial setup and Test failure; borrowing transfers no ownership. **Contextual choice:**
broader resource scope needs per-Test isolation or concurrency-safe restoration;
clearing shared namespaces after Tests does not isolate concurrent executions.
```

**Пропозиція** · 509 символів · −16,0%

```markdown
**Default:** keep simple inputs local. Reserve fixtures for lifecycle, isolation, readiness or boundary duties. Use native adapters for injection, scope, order and cleanup. Keep resources runner-independent. Build subjects explicitly in Tests or composers. **Invariant:** own cleanup from creation through partial setup and failure. Preserve ownership on loans. **Contextual choice:** widen scope only with per-Test isolation or concurrency-safe restoration. Post-Test clearing cannot isolate concurrent runs.
```

<a id="r51"></a>

### 51 · [`testing/selectors-and-page-objects.md`](../../../../skills/engineering-compass/rules/testing/selectors-and-page-objects.md#L1)

**Винеси вердикт перевірки за межі Page Object.**

Обсяг файла після точкових замін — 1 804 → 1 636 символів. Скорочення у файлі — 9,3%, у вибраних уривках — 23,7%.

#### Page Object · oracle · рядки 11–19

Залишити взаємодію в Page Object, а вердикт у тесті. Публічні дії та дескриптори не потрібно дублювати.

**Оригінал** · 709 символів

```text
**Invariant:** Page Objects follow semantic Page parts and expose actions/native handles,
including root navigation. They need not mirror private DOM/region/view trees or expose
both an action and a handle for every element. **Default:** use semantic interaction names, such as
`app.page.editor.toolbar.save()`. **Invariant:** Page Objects never assert, return
pass/fail or hide proof behind `verifySaved`. Observable readiness supports actions,
not the oracle; arbitrary sleeps prove no readiness. Keep private Page support;
extract sections only for independent responsibilities. Widgets need no automatic
Page Object/artificial Page, production barrel, production test dependency or Page
Object test suite.
```

**Пропозиція** · 541 символів · −23,7%

```markdown
**Invariant:** expose actions or native handles by semantic Page part, including root navigation. Avoid mirroring private trees. **Default:** name interactions semantically, e.g. `app.page.editor.toolbar.save()`. **Invariant:** exclude assertions, verdicts and hidden proof like `verifySaved`. Observe readiness for actions only. Never infer readiness from sleeps. Keep Page support private. Extract independent sections only. Require no widget Page Object, synthetic Page, production barrel, production test dependency or Page Object suite.
```

<a id="r52"></a>

### 52 · [`testing/state-preparation.md`](../../../../skills/engineering-compass/rules/testing/state-preparation.md#L1)

**Відрепетируй міграцію на записах попередньої схеми.**

Обсяг файла після точкових замін — 1 142 → 951 символів. Скорочення у файлі — 16,7%, у вибраних уривках — 36,9%.

#### Migration rehearsal · рядки 11–17

Перетворити опис підготовки стану на відтворюваний перехід між схемами. Зберегти три старі стани й окремий позитивний контроль.

**Оригінал** · 517 символів

```text
For a migration that changes existing state, use representative records from
the old schema and rehearse the actual ordered transition, including required
post-migration work and supported interruption or repetition. Read the results
through the supported interface. For example, verify that a previously finished
export remains available until its original deadline, that an expired export is
rejected, and that an unfinished export follows its supported outcome. Check
these separately from a new successful export.
```

**Пропозиція** · 326 символів · −36,9%

```markdown
Rehearse the ordered migration on representative legacy records, including required follow-up and supported interruption or replay. Read through the supported interface. Verify completed exports until their original deadline, rejection after expiry and the specified unfinished outcome separately from a new successful export.
```

<a id="r53"></a>

### 53 · [`testing/stories-and-rendering.md`](../../../../skills/engineering-compass/rules/testing/stories-and-rendering.md#L1)

**Проєктуй канонічні Cases у Stories за посиланням.**

Обсяг файла після точкових замін — 987 → 822 символів. Скорочення у файлі — 16,7%, у вибраних уривках — 25,3%.

#### Case projection · рядки 3–10

Обмежити Stories проєкцією канонічних даних. Рендер не доводить переходу, а провайдер середовища не змінює контрольованості шаблону.

**Оригінал** · 652 символів

```text
**Contextual choice:** Stories are optional Page-owned projections for concrete docs,
visual or accessibility consumers; they mandate no Storybook. Project canonical Case
inputs/outcomes into UI. Tool render configuration/providers belong to that projection,
not a second semantic Case tree. Stories own no Scenario identity/actions/expectations/
proof; rendering proves no transition/reachability. Tests can reuse render config but
own action/observation/proof. Reference another owner's Case without copying it.
Widget-owned Stories need concrete justification. Under the UI rules, environment
providers do not make controlled templates uncontrolled.
```

**Пропозиція** · 487 символів · −25,3%

```markdown
**Contextual choice:** use optional Page Stories for concrete docs, visual or accessibility needs. Require no Storybook. Project canonical Case inputs/outcomes by reference. Keep render config and providers in Stories. Reserve Scenario identity, actions, observations, expectations and proof for Tests and their model. Reuse render config only as setup. Infer no reachability or transition from rendering. Justify widget Stories. Preserve controlled templates with environment providers.
```

<a id="r54"></a>

### 54 · [`testing/test-intent.md`](../../../../skills/engineering-compass/rules/testing/test-intent.md#L1)

**Віднови п’ять вимірів тесту з наявних джерел.**

Обсяг файла після точкових замін — 951 → 895 символів. Скорочення у файлі — 5,9%, у вибраних уривках — 22,5%.

#### Test intent · рядки 13–16

Замінити вимогу до документації пошуком у наявних джерелах. Не перетворити п’ять вимірів на нову обов’язкову таблицю.

**Оригінал** · 249 символів

```text
**Default:** recover these facts from requirement, declaration, body and configuration;
explain non-obvious choices/gaps without mandatory metadata or per-Test tables.

An established unchanged dimension need not be redesigned merely to edit a title.
```

**Пропозиція** · 193 символів · −22,5%

```markdown
**Default:** recover these facts from requirements, declarations, bodies and config. Explain gaps and unusual choices. Require no metadata or tables.

Reuse unchanged dimensions for title edits.
```

<a id="r55"></a>

### 55 · [`testing/ui-support.md`](../../../../skills/engineering-compass/rules/testing/ui-support.md#L1)

**Відокрем допоміжні модулі від автоматичного збору тестів.**

Обсяг файла після точкових замін — 1 224 → 1 140 символів. Скорочення у файлі — 6,9%, у вибраних уривках — 28,1%.

#### Test discovery · рядки 3–6

Зробити явним тригер розширення області виявлення файлів навіть без редагування самого допоміжного коду.

**Оригінал** · 299 символів

```text
Verify that affected support is outside Test collection unless it authors
Tests. For layout, import, discovery and artifact changes, select Tooling
when a widened mapping could expose runner or Story support, even if the
support's contents are unchanged. Preserve semantic owners of Cases and Tests.
```

**Пропозиція** · 215 символів · −28,1%

```markdown
Exclude support from Test collection unless it declares Tests. Select Tooling if layout, imports, discovery or artifact mappings could expose even unchanged runner or Story support. Preserve Case and Test ownership.
```

## Tooling

<a id="r56"></a>

### 56 · [`tooling.md`](../../../../skills/engineering-compass/rules/tooling.md#L1)

**Добери правила за наслідками зміни.**

Обсяг файла після точкових замін — 4 034 → 3 945 символів. Скорочення у файлі — 2,2%, у вибраних уривках — 31,4%.

#### Impact analysis · рядки 8–11

Зберегти випадок зміни поведінки без редагування конфігурації. Усі відповідні власники залишаються обов’язковими.

**Оригінал** · 283 символів

```text
Read every applicable owner in full; several rows may apply. These routes refine
Tooling only. Retain other applicable and local requirements. Establish unknown facts
at their narrow owner before skipping; reclassify causal consequences, including
those without a configuration edit.
```

**Пропозиція** · 194 символів · −31,4%

```markdown
Read all matching Tooling owners fully. Retain other applicable and local rules. Resolve unknowns at the narrowest owner before skipping. Reclassify downstream effects even without config edits.
```

<a id="r57"></a>

### 57 · [`tooling/automation-and-enforcement.md`](../../../../skills/engineering-compass/rules/tooling/automation-and-enforcement.md#L1)

**Сформулюй предикат порушення перед автоматизацією.**

Обсяг файла після точкових замін — 2 139 → 1 858 символів. Скорочення у файлі — 13,1%, у вибраних уривках — 29,4%.

#### Violation predicate · рядки 8–13

Поставити конкретний предикат порушення перед рішенням про власний інструмент. Зберегти допустимі відхилення від Default.

**Оригінал** · 439 символів

```text
**Contextual choice:** custom automation needs an unambiguous narrow invariant that
existing tools/evidence cannot sufficiently express. First state owner, violation
predicate, scope, concrete defect, current-owner insufficiency, smallest mechanism/data
source and distinguishing valid/invalid cases. Prefer an existing executor. Root
orchestration must not copy package rules; preserve justified Default departures and
contextual choices.
```

**Пропозиція** · 328 символів · −25,3%

```markdown
**Contextual choice:** automate only precise, narrow invariants existing tools or proof miss. Specify owner, violation predicate, scope, defect, gap, minimal mechanism and data source. Give valid and invalid cases. Prefer existing executors. Keep package rules local. Respect justified Default departures and contextual choices.
```

#### Redaction · retention · рядки 26–32

Послідовно вказати очищення перед записом, строк доступності та негативні перевірки. Втрата сховища не приховує прогалину.

**Оригінал** · 517 символів

```text
When a command wrapper shortens evidence that a reviewer needs, preserve the
exit status and an exact attempt locator. Filter prohibited values before
passing data to storage and keep the full permitted output recoverable by an
authorized reader through the promised review window. Label omissions. Check
readback for the intended attempt, denied access, expired retention and
storage failure. When the store is unavailable, provide the full permitted
output through an authorized fallback or report the evidence gap.
```

**Пропозиція** · 347 символів · −32,9%

```markdown
When abridging review output, preserve exit status and exact attempt locator. Mark omissions. Redact before storage. Keep full permitted output accessible to authorized reviewers throughout retention. Test exact readback, denied access, expiry and storage failure. On outage, supply full permitted output via authorized fallback or report the gap.
```

<a id="r58"></a>

### 58 · [`tooling/cache.md`](../../../../skills/engineering-compass/rules/tooling/cache.md#L1)

**Перевір повторне використання, інвалідацію й відновлення кешу.**

Обсяг файла після точкових замін — 821 → 564 символів. Скорочення у файлі — 31,3%, у вибраних уривках — 32,0%.

#### Cache invalidation · output restoration · рядки 3–12

Розкласти валідність кешу на відповідність входів, інвалідацію й відновлення виходів. Зберегти заборону імітації зовнішніх ефектів.

**Оригінал** · 804 символів

```text
**Invariant:** cached reuse preserves current guarantees for meaningful inputs and
environment. Old success cannot replace required fresh external effects/current-state
checks. Account for scope/arguments, configuration, dependencies/toolchain/environment
and outputs through verified native mechanisms, not mandatory custom hashes/all-env
lists. Restore consumer-needed outputs, not just logs. Mutable external state needs
sufficient identity/correspondence or fresh execution. Persistent watch/dev startup and publication
are not replayed completion. Preserve applicable noncacheable contracts for persistent,
secret and nondeterministic external checks. Cache changes need valid reuse, relevant
invalidation and restored-output proof; a hit is not a new run and mandates no permanent
double execution.
```

**Пропозиція** · 547 символів · −32,0%

```markdown
**Invariant:** verify reuse, invalidation and consumer output restoration beyond logs. Cover scope, arguments, config, dependencies, toolchain, environment and outputs with verified native mechanisms. Require no custom hash or exhaustive environment list. Match mutable external state reliably or rerun. Execute required fresh effects and live checks. Never replay startup or publication as completion. Honor exclusions for persistent, secret and nondeterministic external checks. Distinguish hits from runs. Require no permanent double execution.
```

<a id="r59"></a>

### 59 · [`tooling/ci-hooks.md`](../../../../skills/engineering-compass/rules/tooling/ci-hooks.md#L1)

**Закріпи сторонні GitHub Actions за повними SHA комітів.**

Обсяг файла після точкових замін — 1 041 → 973 символів. Скорочення у файлі — 6,5%, у вибраних уривках — 19,2%.

#### Least privilege · SHA pinning · рядки 14–18

Звести розподіл прав до принципу найменших привілеїв. Для Actions лишити повний SHA, аудит і пояснення версії.

**Оригінал** · 355 символів

```text
Scope permissions/credentials to need; follow toolchain version owners. Third-party
GitHub Actions use audited full commit SHAs with readable version explanation; persist
checkout credentials only for actual need. Other platforms use supported equivalents.
Hosted labels may roll; retain actual environment identity when runner software affects
the claim.
```

**Пропозиція** · 287 символів · −19,2%

```markdown
Scope permissions and credentials by least privilege. Follow toolchain owners. Pin third-party GitHub Actions to audited full commit SHAs with version notes. Persist checkout credentials only as needed. Use platform equivalents. Record actual runner identity when software affects proof.
```

<a id="r60"></a>

### 60 · [`tooling/commands-graph.md`](../../../../skills/engineering-compass/rules/tooling/commands-graph.md#L1)

**Погодь зміни фактичного графа залежностей.**

Обсяг файла після точкових замін — 2 527 → 2 282 символів. Скорочення у файлі — 9,7%, у вибраних уривках — 28,5%.

#### Dependency graph delta · рядки 18–23

Прив’язати погодження до зміни фактичного графа або сенсу передумов. Переміщення без зміни політики не потребує повторної згоди.

**Оригінал** · 494 символів

```text
**Invariant:** before adding, removing or changing an effective dependency, obtain operator approval of
the recommended structure, including indirect manifest/command/configuration changes
to edges or prerequisite meaning. Show current/target context, policies, reasons for
each changed relation, scope/parallelism/cache/local-CI effects and verification.
Reuse exact prior approval. Relocation preserving graph/policy needs no new graph
approval. Account for any effects on supported outcomes.
```

**Пропозиція** · 368 символів · −25,5%

```markdown
**Invariant:** obtain operator approval before changing effective edges or prerequisites, even indirectly via manifests, commands or config. Show current and proposed graph, policy, reasons per change, scope, parallelism, cache, local/CI and supported outcome impacts, and verification. Reuse exact approvals. Exempt policy- and graph-preserving moves from reapproval.
```

#### Critical path · рядки 33–37

Описати часткову залежність через готовність артефакту. Залишити контроль із невдачею A та справжньою залежністю від B.

**Оригінал** · 367 символів

```text
For a partial dependency in CI/CD, a job consuming the artifact of A may
start while unrelated B runs. Preserve required admission and final delivery
conditions, resource limits and independently reported failures. Check native
invocation timestamps and artifact identity on the critical path, including a
failed A and a case where B actually supplies a prerequisite.
```

**Пропозиція** · 248 символів · −32,4%

```markdown
Let CI/CD consumers start on A’s artifact while independent B runs. Preserve admission, delivery gates, resource limits and separate failure reports. Verify native timestamps and artifact identity on the critical path. Test failed A and required B.
```

<a id="r61"></a>

### 61 · [`tooling/configuration.md`](../../../../skills/engineering-compass/rules/tooling/configuration.md#L1)

**Визнач ефективну ціль запису в режимі читання.**

Обсяг файла після точкових замін — 1 294 → 1 139 символів. Скорочення у файлі — 12,0%, у вибраних уривках — 37,3%.

#### Target resolution · рядки 16–20

Замінити опис ризику процедурою визначення фактичної цілі запису. Локальний запуск може вказувати на зовнішнє сховище.

**Оригінал** · 416 символів

```text
When a write could select an uncertain or materially different target,
establish its effective target through read-only observation first. A local process can use a remote store through a profile,
environment override or default. Read back the resolved resources, including
the account or namespace where relevant, and match them to current authority.
An unidentified or unauthorized target leaves the write pending.
```

**Пропозиція** · 261 символів · −37,3%

```markdown
Before an uncertain or materially redirected write, resolve the target read-only. Check profiles, environment overrides and defaults for remote targets. Match actual resources, account or namespace to current authority. Hold unidentified or unauthorized writes.
```

<a id="r62"></a>

### 62 · [`tooling/delivered-documentation.md`](../../../../skills/engineering-compass/rules/tooling/delivered-documentation.md#L1)

**Замкни локальні посилання в межах комплекту документації.**

Обсяг файла після точкових замін — 900 → 795 символів. Скорочення у файлі — 11,7%, у вибраних уривках — 24,4%.

#### Allowlist · link closure · рядки 3–7

Звести самодостатність документації до комплектування й замкненості локальних посилань. Зберегти дозволені зовнішні джерела.

**Оригінал** · 431 символів

```text
**Invariant:** consumer docs match the candidate and form a self-contained delivered
set selected by an explicit files allowlist/native equivalent. Local links remain inside
the set; package docs cannot depend on root research. Public external-contract references
may link their owners. Do not ship the entire internal history/agent instructions or replace required
reader docs with an unavailable skill during setup deduplication.
```

**Пропозиція** · 326 символів · −24,4%

```markdown
**Invariant:** ship self-contained candidate docs via allowlist or native equivalent. Keep local links inside the set. Allow external public contract links. Avoid root research dependencies and wholesale internal history or agent instructions. Preserve required reader docs when deduplicating setup against unavailable skills.
```

<a id="r63"></a>

### 63 · [`tooling/dependency-roles.md`](../../../../skills/engineering-compass/rules/tooling/dependency-roles.md#L1)

**Оголошуй пряму залежність у фактичного споживача.**

Обсяг файла після точкових замін — 1 233 → 1 083 символів. Скорочення у файлі — 12,2%, у вибраних уривках — 28,2%.

#### Direct dependency · hoisting · рядки 3–8

Назвати критерії класифікації ролі. Установлений транзитивно пакет не замінює декларації безпосереднього споживача.

**Оригінал** · 532 символів

```text
**Invariant:** the narrowest actual consumer declares direct dependencies in roles
matching development/build/delivered use. Hoisting/transitive availability is insufficient.
Account for bundling/externalization, runtime, declarations and support promises; imports
alone do not decide roles. Frameworks are not automatically peers; optional requires a
real absence contract. **Default:** reuse version/catalog owners; manifests retain need/
role. Catalog membership neither declares consumption nor requires installation everywhere.
```

**Пропозиція** · 382 символів · −28,2%

```markdown
**Invariant:** declare direct dev, build and delivered roles at the narrowest consumer. Check bundling, externalization, runtime, declarations and support beyond imports, hoisting or transitives. Justify peer status. Define optional absence behavior. **Default:** reuse version/catalog owners. Keep need and role in manifests. Infer no consumption or blanket installs from catalogs.
```

<a id="r64"></a>

### 64 · [`tooling/entries-delivery.md`](../../../../skills/engineering-compass/rules/tooling/entries-delivery.md#L1)

**Збережи ідентичність артефакту від перевірки до доставки.**

Обсяг файла після точкових замін — 2 229 → 2 032 символів. Скорочення у файлі — 8,8%, у вибраних уривках — 34,4%.

#### Artifact identity · рядки 26–31

Зафіксувати тотожність перевіреного й доставленого артефакту. Розділити вміст пакета, типи та дозвіл на публікацію.

**Оригінал** · 573 символів

```text
Development uses proportional checks, not perpetual packing. Delivery verifies the final
candidate after transformations and delivers **that candidate**; later changes need
corresponding evidence. Record candidate, scope, environment, results and gaps with
sufficient existing facilities. Retain the identity of the exact packed or installed candidate and use
its supported entries for consumer checks. Inspect required files and type
links separately from evaluating specialized compile/declaration cases. Artifact validity infers neither SemVer nor publication authority.
```

**Пропозиція** · 376 символів · −34,4%

```markdown
Scale development checks to risk. Verify and deliver **that candidate** after final transformations. Reverify later changes. Record exact packed/installed identity, scope, environment, results and gaps with adequate existing tools. Test supported consumer entries. Separate file/type-link inspection from special compilation checks. Infer neither SemVer nor publish authority.
```

<a id="r65"></a>

### 65 · [`tooling/native-discovery.md`](../../../../skills/engineering-compass/rules/tooling/native-discovery.md#L1)

**Перевір фактичний склад вибірки інструмента.**

Обсяг файла після точкових замін — 801 → 750 символів. Скорочення у файлі — 6,4%, у вибраних уривках — 14,5%.

#### Native selection · рядки 9–12

Вказати перевірки під час структурних змін. Розрізняти конкретний набір входів і його потужність.

**Оригінал** · 352 символів

```text
File/package additions, moves, renames and removals require affected-selector, consumer,
stale-reference and unwanted-output checks. Generated status/`.gitignore` does not define
every input set. Ordinary content edits need no all-config reread. Collection proves
declarations/selection, not behavior/artifact validity; counts do not establish the set.
```

**Пропозиція** · 301 символів · −14,5%

```markdown
On file/package addition, move, rename or removal, verify selectors, consumers, stale references and unwanted outputs. Check beyond generated status and `.gitignore`. Avoid full config rereads for content edits. Verify actual sets beyond counts. Infer no behavior or artifact validity from collection.
```

<a id="r66"></a>

### 66 · [`tooling/release-policy.md`](../../../../skills/engineering-compass/rules/tooling/release-policy.md#L1)

**Заздалегідь визнач умови продовження, паузи та відкату.**

Обсяг файла після точкових замін — 1 821 → 1 668 символів. Скорочення у файлі — 8,4%, у вибраних уривках — 30,0%.

#### Staged rollout · error budget · рядки 20–26

Стиснути правила рішення про наступний етап. Критичне порушення має окремий пріоритет, а відновлення свого власника.

**Оригінал** · 510 символів

```text
For a staged risky release, agree the eligible comparison baseline, exact
candidate, decision window, sufficient sample and what triggers continuation,
a pause or rollback. Include the agreed error-budget burn signal when it applies.
A confirmed critical breach applies its agreed action even when other signals
are favorable. Read [Operations](../operations.md) for recovery evidence when
the release relies on rollback or another recovery or containment path. The
release owner applies the release condition.
```

**Пропозиція** · 357 символів · −30,0%

```markdown
Before risky staged rollout, agree eligible baseline, exact candidate, window, sufficient sample and proceed/pause/rollback triggers. Include error-budget burn where applicable. Honor confirmed critical breaches despite favorable signals. Read [Operations](../operations.md) for required recovery or containment proof. Have the release owner apply the rule.
```

<a id="r67"></a>

### 67 · [`tooling/toolchain-installation.md`](../../../../skills/engineering-compass/rules/tooling/toolchain-installation.md#L1)

**Відтвори встановлення з фіксованим lockfile.**

Обсяг файла після точкових замін — 1 254 → 970 символів. Скорочення у файлі — 22,6%, у вибраних уривках — 35,6%.

#### Frozen install · рядки 9–13

Перетворити пояснення різниці між відтворенням та оновленням на операцію. Конфлікт lockfile не є дозволом оновити залежності.

**Оригінал** · 394 символів

```text
**Invariant:** reproduction differs from updating. Use native frozen/immutable mode
or equivalent. Manifest/lockfile inconsistency is a defect, not permission to retry
with updates; approved dependency changes may intentionally change resolution. Verify
actual versions, relevant environment differences and reproduction for install-contract
changes, without requiring reinstall for every edit.
```

**Пропозиція** · 275 символів · −30,2%

```markdown
**Invariant:** reproduce with frozen/immutable install or equivalent. Report manifest/lockfile drift. Change resolution only for approved updates. On install-contract changes, verify actual versions, relevant environment differences and reproduction. Skip blanket reinstalls.
```

#### Module resolution · рядки 15–19

Резолюція з робочого каталогу важливіша за оголошену версію. Залишити спосіб розв’язання розбіжності.

**Оригінал** · 404 символів

```text
For an SDK contract question, establish the resolved module and version in the
affected workspace and consult matching documentation or the delivered contract.
A manifest, lockfile and actual import can point to different copies. If published
reference and observed API differ, use a narrow compile or call in that workspace.
A control using a different SDK from the repository root proves its own scope.
```

**Пропозиція** · 239 символів · −40,8%

```markdown
Resolve the SDK and version in the affected workspace. Check matching docs or shipped contracts beyond manifests and locks. On API mismatch, compile or call a minimal example there. Limit root checks against another SDK to their own scope.
```

<a id="r68"></a>

### 68 · [`tooling/verification.md`](../../../../skills/engineering-compass/rules/tooling/verification.md#L1)

**Прив’яжи докази до конкретного запуску й кандидата.**

Обсяг файла після точкових замін — 2 119 → 1 718 символів. Скорочення у файлі — 18,9%, у вибраних уривках — 33,7%.

#### Evidence selection · рядки 5–16

Прив’язати дію до твердження. Для claim про доставку потрібен саме упакований або встановлений кандидат.

**Оригінал** · 875 символів

```text
Establish the concrete defect or evidence gap before proposing tooling changes.
For each affected guarantee, identify its defect, claim, actual invocation
scope, and sufficient observation or pass criterion. Plan proof of the
protected claim. Static checks establish the
property they inspect. Native discovery establishes which inputs are selected.
Build a candidate when outputs, entry resolution, generated files or compiled
composition establish the claim. Run the actual command or applicable tests
when execution, runtime behavior, status or fulfillment matters. Inspect the
native packed or installed candidate when making delivery or consumer claims.
Verify the actual condition and matching attempt for an external effect.
Use the applicable project gate, and add evidence only for unresolved
properties. Record the decisive observation and what it cannot establish.
```

**Пропозиція** · 558 символів · −36,2%

```markdown
Identify the defect or proof gap before proposing changes. Map each affected guarantee to defect, claim, actual scope, observation and pass criterion. Match proof to claim. Inspect static properties. Check native selection. Build for outputs, entry resolution, generation or compiled composition. Execute for runtime, status or fulfillment. Inspect native packed/installed artifacts for delivery or consumer claims. Verify external effects against the exact attempt and condition. Apply project gates. Add proof only for gaps. Record observations and limits.
```

#### Failure attribution · рядки 32–35

Відновити спостереження саме першої невдалої спроби. Пізніший успіх не пояснює попередньої помилки.

**Оригінал** · 316 символів

```text
For an intermittent CI failure, confirm the actual tool mode retains evidence
for the first failed attempt. Read that attempt's trace or log using the exact
candidate, job, environment and attempt identity. A successful retry establishes
its own outcome and leaves the first failure open when its evidence is absent.
```

**Пропозиція** · 232 символів · −26,6%

```markdown
For intermittent CI failures, verify first-failure retention in the actual tool mode. Retrieve that trace or log by candidate, job, environment and attempt. Record retry success separately. Leave missing first-failure evidence open.
```

## UI

<a id="r69"></a>

### 69 · [`ui.md`](../../../../skills/engineering-compass/rules/ui.md#L1)

**Перевір, чи можна знайти стан або дію без підказки.**

Обсяг файла після точкових замін — 2 699 → 2 644 символів. Скорочення у файлі — 2,0%, у вибраних уривках — 18,2%.

#### Discoverability · рядки 7–10

Замість опису бажаної видимості перевіряти шлях від точки входу без підказок. Не втратити пріоритет статусу та доступні альтернативи.

**Оригінал** · 303 символів

```text
**Default:** make the relevant status or permitted action discoverable from
the user's entry in each affected state and transition. Give status priority
when action would mislead. Preserve context, informed consent, refusal and
accessible alternatives. Check discoverability without supplying the route.
```

**Пропозиція** · 248 символів · −18,2%

```markdown
**Default:** expose status or permitted actions from the user’s entry in each affected state and transition. Prioritize status over misleading actions. Preserve context, informed consent, refusal and accessible alternatives. Test unaided discovery.
```

<a id="r70"></a>

### 70 · [`ui/composition.md`](../../../../skills/engineering-compass/rules/ui/composition.md#L1)

**Прив’яжи дані, статус і дії до одного запиту.**

Обсяг файла після точкових замін — 4 700 → 4 431 символів. Скорочення у файлі — 5,7%, у вибраних уривках — 31,5%.

#### Request identity · рядки 32–35

Зберегти конкретний конфлікт A і B. Не вимагати видаляти ще придатні дані A, поки завантажується B.

**Оригінал** · 302 символів

```text
When a request changes, keep visible data, status and actions tied to the
same known identity. If results for A remain visible while B loads, identify
them as A and make any allowed action explicitly target A. Otherwise make
that action unavailable. A late response for A cannot replace the accepted B.
```

**Пропозиція** · 196 символів · −35,1%

```markdown
Bind data, status and actions to one known request identity. While B loads, label retained A data and target A explicitly or disable the action. Prevent late A responses from replacing accepted B.
```

#### Encapsulation · state ownership · рядки 39–45

Закріпити власника за інваріантом і створеним ресурсом. Не піднімати кожну спільну гарантію на рівень Page.

**Оригінал** · 552 символів

```text
**Invariant:** design a widget as a module: bounded problem, invariants, narrow
interface, encapsulated implementation and composition. Independent subproblems
define inner owners, not consumer count. State belongs to its invariant owner;
created resources to their composition. Widget-owned state stays private; state
owned elsewhere arrives through narrow inputs/actions. Shared guarantees need
their actual coordination owner rather than automatically moving to Page/global
state. Keep orchestration and controlled rendering distinct inside widgets.
```

**Пропозиція** · 389 символів · −29,5%

```markdown
**Invariant:** encapsulate each widget’s problem, invariants, composition and implementation behind a narrow interface. Split by independent subproblem. Keep local state private with its invariant owner and resources with their creator. Pass external state through narrow inputs/actions. Coordinate shared guarantees at their actual owner. Separate orchestration from controlled rendering.
```

<a id="r71"></a>

### 71 · [`ui/customization.md`](../../../../skills/engineering-compass/rules/ui/customization.md#L1)

**Обмеж SlotSet безпосередніми публічними дочірніми поданнями.**

Обсяг файла після точкових замін — 2 877 → 2 503 символів. Скорочення у файлі — 13,0%, у вибраних уривках — 40,0%.

#### Contract migration · рядки 20–26

Замість оцінки простоти за числом Slot перевірити покриття можливостей. Урахувати запланованих і невідомих клієнтів.

**Оригінал** · 545 символів

```text
Remove a Slot only when its capability is obsolete or completely satisfied by
the intended contract. One implementation or zero current users is insufficient
if an accepted plan still needs replacement. Unknown external usage is not absent
usage. Removing a replacement point need not merge an independent child into its
parent. Moving alternatives behind configuration flags is not simplification.
Migrate to the target without compatibility-only parallel forms; fewer Slots or
successful rendering alone does not prove the transition complete.
```

**Пропозиція** · 303 символів · −44,4%

```markdown
Retire a Slot only when obsolete or fully replaced. Honor planned replacements despite one implementation or zero users. Keep unknown usage open. Preserve independent children where needed. Avoid flag-based substitutes and compatibility-only duplicates. Verify migration beyond Slot counts or rendering.
```

#### SlotSet · рядки 30–34

Назвати форму контракту і межу вкладеності. Не вимагати окремих пакетних входів для приватних точок заміни.

**Оригінал** · 390 символів

```text
**Invariant:** a SlotSet is a flat set of one owner's immediate public child
presentations, named by semantic role. Each takes its narrow child interface,
not parent props/resources. Expose explicit semantic leaves, not a barrel of the
private tree. Deeper customization belongs to that deeper owner's contract, not
parent path maps. Private app slots do not each require a package subpath.
```

**Пропозиція** · 258 символів · −33,8%

```markdown
**Invariant:** expose immediate public child presentations as one flat SlotSet keyed by role. Pass narrow child interfaces. Hide parent resources and private trees. Delegate deeper customization to child owners. Require no per-slot subpaths for private apps.
```

<a id="r72"></a>

### 72 · [`ui/design-system.md`](../../../../skills/engineering-compass/rules/ui/design-system.md#L1)

**Порівнюй кожну поверхню з її власною базовою версією.**

Обсяг файла після точкових замін — 12 031 → 11 280 символів. Скорочення у файлі — 6,2%, у вибраних уривках — 29,9%.

#### Pattern reuse · рядки 9–16

Розкласти намір на пошук шаблону, локальне застосування й мінімальний перегляд. Якщо змінюється продуктова гарантія, обов’язково повернутися до планування.

**Оригінал** · 606 символів

```text
**Invariant:** for every UI design, implementation, or review task, find the
affected UI owner and the applicable system rules, components, and references
before deciding what to change. Identify the required outcome and what must be
preserved. If an established pattern covers the outcome, apply it to the local
composition. If its guarantee or boundary obstructs the outcome, propose the
smallest sufficient revision with rationale, owner, affected consumers, and
proof. Changing a product guarantee brings its semantic planning and
review into scope. A local exception needs a concrete scope and reason.
```

**Пропозиція** · 375 символів · −38,1%

```markdown
**Invariant:** before UI design, implementation or review decisions, identify owner, applicable rules, components, references, outcome and preserved guarantees. Reuse fitting patterns locally. If blocked by their contract, propose the minimal revision with rationale, owner, consumers and proof. Plan and review changed product guarantees. Scope and justify local exceptions.
```

#### Baseline selection · рядки 25–31

Розрізнити три стани профілю. Недоступність джерела знань не дає підстав створити нову базу.

**Оригінал** · 406 символів

```text
When a shared profile is absent, derive a local working baseline from
consistent existing surfaces, active tokens and the component actually used
in the affected scope. Name the sources and scope. Report conflicting evidence
to the owner as an unresolved shared decision.

An inaccessible profile is unknown. For a confirmed first interface
without reusable surfaces use a neutral, scoped platform baseline.
```

**Пропозиція** · 314 символів · −22,7%

```markdown
Without a shared profile, derive and cite a scoped baseline from consistent surfaces, active tokens and the actual component. Escalate conflicts as unresolved shared decisions.

Treat inaccessible profiles as unknown. For a confirmed first UI with no reusable surfaces, use a neutral platform baseline scoped to it.
```

#### Revision control · рядки 54–63

Назвати базу редагування та правило стабільності ID. Приклад A/B2 зберегти як перевірку коректної пари.

**Оригінал** · 668 символів

```text
For edits use the last shown revision of the affected variant unless the
operator chooses another baseline. A new draft alone leaves that baseline
intact. For comparison show the requested pair, including the edited
revision when requested. After A versus B2, a request to revise B and
compare again edits B2 and compares A with B3. A participant's preference
cannot change the operator's chosen basis.
Record feedback against variant, frame and transition IDs. Recheck
classification on each round, including changed goals or constraints.
Keep stable IDs while meaning holds. Reconcile frames, models, maps and
rules together and reopen materially affected decisions.
```

**Пропозиція** · 443 символів · −33,7%

```markdown
Edit the variant’s last shown revision unless the operator selects another. Ignore unshown drafts and participant preferences for baseline selection. Show the requested pair. After A vs B2, revising B yields A vs B3. Bind feedback to variant, frame and transition IDs. Reclassify each round against current goals and constraints. Retain IDs for unchanged meaning. Reconcile frames, models, maps and rules. Reopen materially affected decisions.
```

#### Approval scope · рядки 74–80

Зв’язати рішення з ревізією й покриттям умов. Зберегти блокування запиту на погодження за відсутності обов’язкового доказу.

**Оригінал** · 467 символів

```text
Approval covers an identified decision, scope and revision. For each
applicable agreed state, width and transition, require matching frames or
observations, the expected behavior and verified outcome. Trace checks to
the actual frame, transition and revision. Retain earlier evidence only
where its inputs and claim still hold. Explain any inapplicability. Missing
or failed required checks and unresolved material findings block a request
for approval of that scope.
```

**Пропозиція** · 348 символів · −25,5%

```markdown
Bind approval to decision, scope and revision. For each agreed state, width and transition, trace expected and verified behavior to matching frames or observations and exact revisions. Justify exclusions. Reuse proof only for unchanged inputs and claims. Block approval requests on missing or failed required checks or unresolved material findings.
```

#### Baseline comparison · рядки 178–182

Назвати умови підтвердження спільної риси. Потрібне незалежне спостереження користувача та порівняння обох поверхонь з їхніми базами.

**Оригінал** · 367 символів

```text
A shared trait is confirmed when the operator independently names its
supporting common feature, and the feature is new or more apparent on both
surfaces than on their own baselines. Where a reference is relevant, show the
difference from it as well. Check hierarchy, readability, contrast,
affordances and state recognition across affected themes, widths and states.
```

**Пропозиція** · 283 символів · −22,9%

```markdown
Confirm traits only when the operator independently names a common feature new or clearer on both surfaces versus their own baselines. Show relevant reference deltas. Check hierarchy, readability, contrast, affordances and state recognition across affected themes, widths and states.
```

<a id="r73"></a>

### 73 · [`ui/pattern-catalog.yaml`](../../../../skills/engineering-compass/rules/ui/pattern-catalog.yaml#L1)

**Відбирай патерни за метою, потребами й обмеженнями.**

Обсяг файла після точкових замін — 103 421 → 103 121 символів. Скорочення у файлі — 0,3%, у вибраних уривках — 28,3%.

#### Candidate selection · рядки 5–7

Скоротити лише значення політики пошуку. Категорія продукту допомагає знайти референси й не бере участі у відборі чи ранжуванні.

**Оригінал** · 388 символів

```text
  matching: "Search all three pattern sections. Evaluate candidates by user goal, user needs, and task constraints."
  product_category: "Use product category only to find references. It must never filter, prioritize, or break ties between pattern candidates."
  compatibility: "Compatibility links are advisory. Check prerequisites, exclusions, and composition conditions for the actual task."
```

**Пропозиція** · 289 символів · −25,5%

```yaml
  matching: "Assess all three sections against user goals, needs and task constraints."
  product_category: "Use category only for reference lookup. Never filter, rank or break ties by it."
  compatibility: "Treat links as hints. Check task prerequisites, exclusions and composition conditions."
```

#### Source attribution · рядки 9–10

Стиснути саме настанови роботи з джерелами. Локальну перевірку, версію контракту, межі макета та поведінкову перевірку залишити явними.

**Оригінал** · 671 символів

```text
  source_lookup: "Use the local descriptions as starting evidence. Search available project files first for corroboration and examples. When useful, search public sources for the named work or the provided terms."
  source_evidence: "When sources were searched, identify the exact example and variant or version that was actually found. For an API or behavior claim, identify the governing component contract separately from its preview, including its version when relevant to the finding. State which specific feature it supports and what remains open. Treat static mockups as evidence of composition. Verify claims about interaction through a relevant behavioral scenario."
```

**Пропозиція** · 470 символів · −30,0%

```yaml
  source_lookup: "Start with local descriptions. Check project files first for examples and corroboration. If useful, search publicly by work or supplied terms."
  source_evidence: "After lookup, cite the actual example and variant or version. For API or behavior claims, distinguish the governing contract and relevant version from its preview. Name supported features and gaps. Use static mockups for composition. Verify interaction through relevant behavioral scenarios."
```

<a id="r74"></a>

### 74 · [`ui/platform-interaction.md`](../../../../skills/engineering-compass/rules/ui/platform-interaction.md#L1)

**Узгодь доступність, поведінку й видимий стан елемента.**

Обсяг файла після точкових замін — 3 334 → 2 965 символів. Скорочення у файлі — 11,1%, у вибраних уривках — 37,0%.

#### Interaction contract · рядки 22–29

Звести доступність і поведінку до спільного контракту. Відокремити можливість фокуса від можливості виконання дії.

**Оригінал** · 650 символів

```text
Visible state, accessibility semantics, and actual interaction express one contract.
Define purpose, state, actions, supported inputs, and their platform accessibility
meaning. Roles, names, state attributes, keyboard and focus behavior follow that
contract. Unavailable actions cannot initiate through supported UI input methods;
disabled appearance alone is insufficient. Inertness does not impose a universal
focusability policy: focus, explanation, and other interactions remain contractual.
Availability arrives through the prepared interface; domain preconditions remain
enforced by the operation owner and are not safeguarded only by a button.
```

**Пропозиція** · 400 символів · −38,5%

```markdown
Align visible state, accessibility and interaction. Map purpose, state, actions and inputs to roles, names, attributes, keyboard and focus behavior. Block unavailable actions across all supported inputs, beyond disabled styling. Specify focusability, explanations and other interactions independently. Pass availability via the prepared interface. Enforce domain preconditions at the operation owner.
```

#### Single-pointer alternative · рядки 40–44

Позначити, коли перетягування можна замінити. Клавіатурний шлях перевіряється окремо.

**Оригінал** · 348 символів

```text
When drag moves or reorders an item and the gesture is incidental to the
task, provide and exercise an equivalent single-pointer path without dragging.
For example, a Move action can offer a destination choice. Check the keyboard
path separately. Verify an allowed move and the result for a disallowed
destination under the same operation contract.
```

**Пропозиція** · 229 символів · −34,2%

```markdown
For nonessential drag-to-move or reorder, offer and test a drag-free single-pointer alternative such as Move with destination selection. Test keyboard separately. Verify allowed and forbidden destinations under the same contract.
```

<a id="r75"></a>

### 75 · [`ui/state-transition-maps.md`](../../../../skills/engineering-compass/rules/ui/state-transition-maps.md#L1)

**Відокрем підтвердження ефекту від доступності наступної дії.**

Обсяг файла після точкових замін — 4 048 → 3 813 символів. Скорочення у файлі — 5,8%, у вибраних уривках — 22,8%.

#### Reconciliation · pending state · рядки 17–27

Стиснути політику очікування до дій над доступністю та початковою спробою. Не закрити невизначений стан тільки через вихід із подання.

**Оригінал** · 737 символів

```text
Combine techniques by phase or justify another response by the same
constraints. Keep actual effect status with its owner. Specify timeout,
unknown outcome, late or duplicate responses, focus and announcement,
cancellation and safe retry where applicable. Leaving a view alone proves
no cancellation. During waits and unknown outcomes keep unsafe actions
unavailable, including repeats and actions that require confirmed success.
Cover all supported inputs and shortcuts. Keep independent work usable.
Verify that each operation owner rejects bypasses. Surface permitted
reconciliation of the original attempt.
If unavailable, show uncertainty and the recovery gap. Reconciliation
remains unmet. A single decision need not produce a map.
```

**Пропозиція** · 571 символів · −22,5%

```markdown
Combine responses by phase or justify alternatives under equal constraints. Keep effect status at its owner. Cover applicable timeouts, uncertainty, late/duplicate replies, focus, announcements, cancellation and safe retries. Never infer cancellation from navigation. While pending or unknown, block unsafe repeats and dependent actions across inputs and shortcuts. Preserve independent work. Test bypass rejection at each owner. Offer authorized reconciliation of the original attempt or show uncertainty and the open recovery gap. Require no map for one decision alone.
```

#### Read-after-write verification · рядки 60–63

Назвати перевірку фактичного стану після Undo. Відокремити сплив строку, підтверджену помилку та невідому компенсацію.

**Оригінал** · 294 символів

```text
When the UI promises undo, verify the restored persisted state by reading
it again, including the owner of any affected external effect. Show expiry,
confirmed failure or unconfirmed compensation with its own status and
available action. Show successful restoration when the source confirms it.
```

**Пропозиція** · 225 символів · −23,5%

```markdown
For Undo, reread persisted state at its owner, including external effects. Show expiry, confirmed failure or uncertain compensation with distinct statuses and available actions. Report restoration only on source confirmation.
```

<a id="r76"></a>

### 76 · [`ui/styling-contracts.md`](../../../../skills/engineering-compass/rules/ui/styling-contracts.md#L1)

**Обмеж стилізацію підтримуваним API.**

Обсяг файла після точкових замін — 840 → 640 символів. Скорочення у файлі — 23,8%, у вибраних уривках — 24,7%.

#### Styling API · рядки 3–12

Закріпити зміни за контрактом оформлення. Залишити відмінність між візуальним варіантом, дією і заміною дочірнього компонента.

**Оригінал** · 810 символів

```text
The owner defines its supported styling surface, preserving behavior/actions.
Avoid arbitrary DOM/platform passthrough and dependence on private markup.
**Default:** narrow appearance values configure one cohesive implementation;
density/variant options undergo the same responsibility analysis. Concrete caller
needs can justify tokens, CSS variables, class hooks, or other points with explicit
target, scope, defaults, and precedence. Neither `className` nor `style` is universally
forbidden. Styling does not authorize replacing semantic actions with event props
or removing Slots by hiding implementations behind conditionals. Ordinary state/
availability conditions alone need not be a Slot. Remove obsolete styling surfaces
with their causal uses. No CSS system or visual-test infrastructure is mandated.
```

**Пропозиція** · 610 символів · −24,7%

```markdown
Define the styling API at its owner. Preserve behavior and actions. Avoid arbitrary passthrough and private markup dependencies.
**Default:** configure one cohesive implementation with narrow visual inputs. Check density and variant responsibilities too. Justify tokens, CSS variables or class hooks by caller need. Specify target, scope, defaults and precedence. Allow justified `className` and `style`. Preserve semantic actions and Slots. Avoid replacing them with event props or conditionals. Require no Slot for ordinary state alone. Retire obsolete surfaces with consumers. Mandate no CSS or test system.
```

<a id="r77"></a>

### 77 · [`ui/verification.md`](../../../../skills/engineering-compass/rules/ui/verification.md#L1)

**Перевір ранню дію за затриманої ініціалізації.**

Обсяг файла після точкових замін — 2 430 → 2 224 символів. Скорочення у файлі — 8,5%, у вибраних уривках — 27,7%.

#### Screen reader testing · рядки 31–35

Прямо назвати пристрій спостереження. Перевірити реальне оголошення, фокус і наступну дію, зокрема після повторного рендера.

**Оригінал** · 368 символів

```text
- For an important asynchronous status, check its semantics and actual
  announcement with the supported screen reader on the target platform.
  Use the actual terminal for a terminal UI and the supported real browser
  for web. Where focus stays in place, observe it before and after and try
  the next action. Re-rendering the same outcome should avoid another announcement.
```

**Пропозиція** · 292 символів · −20,7%

```markdown
- Verify important async status semantics and announcements with the supported screen reader on the target platform in a real terminal or supported browser. For stationary focus, compare before/after and try the next action. Check that rerendering the same result avoids repeat announcements.
```

#### Delayed initialization · рядки 36–40

Задати керовану затримку й перевірити, чи рання дія не виконується двічі або після заборони.

**Оригінал** · 377 символів

```text
- When a rendered control precedes client readiness, delay initialization and
  try the first action. An available action has its promised effect once.
  An unavailable action communicates its status and leaves no delayed effect
  from the early attempt. Verify that allowed early input survives readiness,
  then that the first allowed action after initialization has its effect once.
```

**Пропозиція** · 247 символів · −34,5%

```markdown
- Delay client initialization after rendering. Activate early. Verify one effect if available, or visible unavailability and no deferred effect otherwise. Preserve permitted early input. Verify the first allowed post-init action takes effect once.
```
