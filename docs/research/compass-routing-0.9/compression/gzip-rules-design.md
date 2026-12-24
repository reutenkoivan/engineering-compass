# Engineering Compass · Компресія за маршрутом читання

Пропозиція для ревізії `b9e2378dac04084a0caa05173f876cd723214ed8` · 19.12.2026. Скіл і тести залишилися без змін. Описані варіанти можна оцінювати окремо. Англомовні уривки є чернетками для порівняння обсягу.

**Мета.** Зменшити текст, який виконавець читає для конкретного результату, зі збереженням застосовності правил, їхньої сили, умов, винятків і доказів. Окремо рахувати кількість послідовних раундів читання. Зменшення розміру каталогу саме по собі не гарантує жодного з цих результатів.

## 1. Що переносимо з gzip

Gzip визначає контейнер. Метод DEFLATE поєднує посилання LZ77 на попередній текст і кодування Гаффмана. Коди можуть бути фіксованими або заданими для окремого блока. Блок може і зберігатися без стиснення. Історія LZ77 може перетинати межу блока. [RFC 1951, §2 та §3.2](https://www.rfc-editor.org/rfc/rfc1951.html#section-2) і [RFC 1952, §2.3](https://www.rfc-editor.org/rfc/rfc1952.html#section-2.3).

| Механізм | Як його застосувати | Межа аналогії |
| --- | --- | --- |
| Зворотне посилання LZ77 | Дай повне визначення один раз. Спирайся на вже прочитане правило. Додай локальну умову чи відмінність. | Markdown-посилання не завантажує текст. Якщо його немає в контексті, треба отримати власника або залишити коротку локальну вимогу. |
| Ковзне вікно | Перевіряй наявність повного тексту для конкретного виконавця й ревізії. Після втрати контексту віднови потрібну частину. | Позначка «читав» не гарантує теперішньої доступності. Розмір вікна DEFLATE не задає розмір контексту LLM. |
| Частотне кодування | Витрачай менше слів на часті рішення. Користуйся предметними дієсловами й сталими термінами. Рідкісні умови розкривай у відповідній гілці. | Частота описує витрати. Вона не визначає обов’язковість норми. Абревіатури зі спеціальним декодером можуть збільшити витрати. |
| Блоки та їхні заголовки | Групуй вимоги з однаковим тригером і споживачем. Включай у ціну кожного поділу опис маршруту, переходи, можливі додаткові читання. | Випадковий доступ і незалежні входи треба спроєктувати окремо. |
| Літерали та нестиснені блоки | Залишай явно сформульовані винятки, короткі самодостатні правила, відмінні гарантії. | Подібність слів не встановлює еквівалентності умов. |
| Перевірка цілісності | Віднови структуровані дані й порівняй з оригіналом. Для правил зістав поведінку на однакових прикладах. | CRC32 та розмір у gzip стосуються даних. Для природної мови немає еквівалентної перевірки значення за контрольним числом. |

## 2. Де є виграш

Для 76 Markdown-файлів перевірено послідовності з восьми слів без урахування регістру. Позиції, що належать хоча б одному збігу в іншому файлі, враховано один раз. Таких позицій 200 із 22 634, або 0,88%. Для 16 слів збігів не виявлено. Перевірка охоплює англійські слова й числа з внутрішніми дефісами та апострофами. Вона пропускає перефразування й не оцінює економію токенів.

Для контролю сам gzip із рівнем 9 стиснув 169 801 байт Markdown до 81 084 байтів окремими потоками, до 64 410 байтів групами за 11 доменами й до 56 565 байтів одним потоком. Використано Python 3.14.4, zlib 1.2.12, лексикографічний порядок відносних шляхів і склеювання без додаткових розділювачів. Це розмір передавання байтів. При читанні розпакованих документів модель знову отримує весь вибраний текст.

### Маршрути з попередньої діагностики

Перевірено ревізію та відбитки карти й 77 файлів з [архіву діагностики](../archives.md#archive-baseline-dec-19-compass-12-zip). Використано поле `reads` у 12 повних сесіях одного сценарію LLM Wiki. Вісім первинних сесій і чотири повні технічні повтори. Незавершені спроби не додано вдруге. Кожен файл врахований один раз на сесію.

| Файл | Сесії force з прочитанням | Символи сумарно |
| --- | ---: | ---: |
| context-map.md | 6 | 39 420 |
| rules/documentation.md | 6 | 7 254 |
| rules/product.md | 6 | 4 572 |
| rules/product/supported-contracts.md | 6 | 20 340 |
| rules/code.md | 5 | 18 235 |
| rules/code/state-values.md | 5 | 14 935 |
| Разом | 6 | 104 756 |

На карту й верхні файли доменів припадає 69 481 символ, або 66,3%. Там є також предметні норми, тож це верхня межа обсягу матеріалу для аналізу. У шести сесіях hint трасування не підтвердило читання карти чи файлів rules. Це окреме питання активації. З цієї вибірки не можна визначити частоту UI, Testing чи інших доменів у звичайній роботі.

## 3. Як організувати файли

```text
engineering-compass/
├── principles.md                    сила норм і спільні принципи
├── context-map.md                   один алгоритм вибору та 11 входів
└── rules/
    ├── code.md                      локальні тригери й правила домену
    ├── code/                        предметні правила
    ├── testing.md
    ├── tooling.md
    ├── ui.md                        вибір суміжних блоків одного рівня
    ├── ui/
    │   ├── design-system.md         спільна частина й вхід до каталогу
    │   ├── visual-comparison.md     запропоновано виокремити
    │   ├── formal-review.md         запропоновано виокремити
    │   ├── visual-profile.md        запропоновано виокремити
    │   ├── pattern-catalog.yaml     повне джерело даних
    │   └── …                        решта UI-правил без змін
    └── …                            решта доменів без змін
```

Порядок читання і граф посилань мають окремі функції. Карта приводить до відповідальних доменів. Домен вибирає цілі файли. Посилання на уточнення не означає автоматичного рекурсивного завантаження всіх сусідів. Обов’язкову передумову треба прочитати повністю до залежного рішення. Повторно входити до вже прочитаної гілки варто лише за нових наслідків, зміни ревізії або втрати тексту.

### Спільний алгоритм

У [чинній карті](../../../../skills/engineering-compass/context-map.md) координатор визначає домени, порядок читання й повторне використання. Варіант нижче зберігає всі 11 виходів і додає загальну умову виключення гілки. У проєкті з локальними правилами їхній пріоритет зберігається. Стислі предикати нижче потребують перевірки на граничних випадках.

```md
# Engineering Compass Context Map

Read this map fully. Match the current question, action and known consequences to every applicable owner. Each exclusion is insufficient alone. Resolve uncertain scope at its narrow owner.

Keep other applicable and local rules. Each table refines its own scope. Exclude a branch only on established facts. Read selected owners in full. Reuse complete current text held by this executor. Batch missing or stale siblings. Wait for completion, then select children in a later call. Stop where no child applies. Reclassify new consequences. Only explicit Setup traverses all branches.

Select by content and consequences across task groups, including evidence and external effects. Supply applicable rules with actual inputs. Preserve project precedence. Resolve missing or conflicting mandatory configuration before dependent decisions. Continue independent work.

In isolated rounds select per result and per assessment. Testing governs evidence sufficiency, including separate prerequisite assessments. Product owns review validity and prerequisites. Integrations covers external effects and their conditions.

| Owner | Load for | Insufficient alone |
| --- | --- | --- |
| [Code](rules/code.md) | Substantive development, edits, refactoring or review, including private code. Module impact, interfaces, exports, decomposition, dependency direction, frontend structure or entry delegation, value/state/resource ownership, validation, failure, async, retry, diagnostics, groups, ordering, effect confirmation, code/protocol/persistence names, dependencies, algorithms, performance. Include code comments for extraction and JSDoc affecting types/contracts. | Spelling outside exports, reading unchanged code, running unchanged commands. |
| [Terminology](rules/terminology.md) | Choose or revise semantic names in code, authored contracts, persistent names, substantive docs or explanations. | Accepted terms unchanged, spelling only. |
| [Refactoring](rules/refactoring.md) | Plan, execute or review structural changes preserving guarantees or meaning in implementation, tests, tooling or docs. | Formatting, mechanical import sorting, spelling. |
| [Documentation](rules/documentation.md) | Comments, JSDoc, repo docs, terms or titles in prose, doc ownership or lifecycle, substantive guidance, design or contract explanations even in chat. | Spelling only, status or established facts alone. |
| [Product](rules/product.md) | Stage prerequisites, independent review eligibility, approval or validity including Architecture review completion. Inputs, outcomes, transitions, invariants, supported guarantees and their material revision or review. Include activation, availability or access via metadata, commands, types, JSDoc and internal tools. | Mechanical preservation, ordinary status lookup. Check subject separately. |
| [Behavior](rules/behavior.md) | Define, change, restore, assess or reconcile a specific canonical Scenario or Check with implementation or evidence now. Include standalone Checks and unchanged Test files. | Paths, state models, plans retaining the model while changing mechanisms, lifecycle, effects or proof. Route these separately. |
| [Testing](rules/testing.md) | Plan, design, implement, assess or maintain proof. Include changes to covered guarantees, Scenarios, environments or execution, Test data, declarations, Stories, rendering and support even with unchanged proof. | Run existing tests or read an unchanged test only for contract facts. |
| [UI](rules/ui.md) | Design systems and shared visual decisions across UI, docs, research or planning. Interactive text controls, navigation, focus, presentation, composition, styling, view state, single transitions, timing, recovery, availability, interactions, accessibility, semantic view interfaces, customization. | Noninteractive CLI, UI consumer of headless code, placement with fixed UI duties, mechanical view import, testing unchanged UI. |
| [Integrations](rules/integrations.md) | Another owner's contract, even in-process. Include configuration, translation, effects, resources, lifecycle, real resources and uncertain outcomes. | HTTP mention, pure stub data, unchanged native tool I/O, reading unchanged adapters. |
| [Tooling](rules/tooling.md) | Configuration, commands, task graph, discovery, inputs, toolchain, manifests, CI, hooks, builds, entry maps, shipped docs/examples, publication intent, versions, channels, compatibility, artifacts. Include discovery for file/package additions, moves, renames or removals. | Run unchanged commands, CLI/compiler feature without tooling effects. |
| [Operations](rules/operations.md) | Release recovery or containment proof including post-rollback, actionable alert delivery, aggregate operational metrics and series budgets. | Nonrelease recovery, diagnostic event without alert or metric impact. |
```

Короткими вказівками нижче замінюються лише перші вступні абзаци після `## Select complete owners` у трьох файлах. Локальні таблиці, приклади, правила завершення й предметні винятки зберігаються.

- [code.md](../../../../skills/engineering-compass/rules/code.md) — Apply Context Map selection to all affected Code responsibilities and consequences.
- [testing.md](../../../../skills/engineering-compass/rules/testing.md) — Apply Context Map selection within Testing.
- [tooling.md](../../../../skills/engineering-compass/rules/tooling.md) — Apply Context Map selection within Tooling, including effects without config edits.

Прямому виконавцю з готовим набором джерел не потрібно повторно обирати їх. Якщо він сам добирає правила за новими наслідками, йому потрібна актуальна карта. Передача задачі не переносить пам’ять автоматично.

### Відмежування спільної норми від різних гарантій

У [Code → Retries](../../../../skills/engineering-compass/rules/code/retries.md) автор операції встановлює логічну ідентичність, бюджет і безпечність повтору. У [Integrations → Retries](../../../../skills/engineering-compass/rules/integrations/retries.md) при роботі з провайдером перевіряють фізичні спроби SDK, область та строк захисту. [Integrations → Effects](../../../../skills/engineering-compass/rules/integrations/effects.md) визначає достатній доказ саме для первинної зовнішньої спроби.

Якщо запис міг відбутися, загальна можливість дедуплікації не скасовує вимогу встановити спосіб підтвердження й звірки в провайдера перед рішенням про повтор. Наприклад, конфлікт запису може належати іншому автору. Спільне слово «retry» не виправдовує злиття трьох файлів. За суто локальної операції провайдерські деталі залишаються закритими.

## 4. Блоки з незалежними умовами читання

Сьогодні [ui.md](../../../../skills/engineering-compass/rules/ui.md) скеровує виконавця в [design-system.md](../../../../skills/engineering-compass/rules/ui/design-system.md), а той за окремої умови у повний каталог. Додаємо до першого рівня три сусідні файли. Якщо умови відомі, їх можна прочитати разом зі спільною частиною. Каталог зберігає свій поточний порядок.

```text
                                Чинне                  Запропоноване
ui.md                           → design-system.md     → design-system.md
                                                        + visual-comparison.md  за умовою
                                                        + formal-review.md      за умовою
                                                        + visual-profile.md     за умовою
design-system.md                → pattern-catalog.yaml → pattern-catalog.yaml  за умовою
```

Варіант додаткових рядків для `ui.md`

```md
Alongside Design systems read every applicable entry.

- [Comparison](ui/visual-comparison.md) for variants, edits, feedback, iteration or comparison.
- [Formal review](ui/formal-review.md) for formal research, Lo-fi, Hi-fi, staged review, eligibility or applicable review checks.
- [Profile](ui/visual-profile.md) for shared visual traits, style, adoption, profile capture, comparison or relevant checks on contrast, surfaces, amounts, motion, focus or grouping.
```

| Джерело в design-system.md | Результат | Символи |
| --- | --- | ---: |
| 1–51, 72–96, 197–210 | Спільні правила, сфера, класифікація, погодження, межі формальної роботи та передача | 5 135 |
| 52–71 | visual-comparison.md | 1 124 |
| 97–149 | formal-review.md з назвою | 3 124 |
| 150–196 | visual-profile.md | 2 694 |

У спільній частині уточнено дві відсилки «нижче». Збережено обмеження щодо повноважень, погодження й відмінності ескізу від формального етапу. Застосовні перевірки контрасту, руху чи фокусу підключають профіль також у локальній роботі. Під час поділу слід окремо перевірити, чи всі ці умови спрацьовують. Саме структурне переміщення ще не дає такої гарантії.

При читанні всіх блоків гілка UI без карти й каталогу зростає з 14 730 до 15 239 символів. Це ціна навігації у 509 символів. Для локального вибору сфери без спеціальних умов гілка зменшується до 8 297. Якщо маршрут завжди потребує всіх блоків, вигоди від поділу для нього немає. Поділ корисний, коли в середньому пропущені блоки заощаджують понад 509 символів і нові переходи не погіршують вибір.

Потрібно переприв’язати прямі переходи з контрактів [UI design](../../../../skills/engineering-compass/workflow/tasks/design/ui-design.md), [Visual A/B testing](../../../../skills/engineering-compass/workflow/tasks/assessment/visual-ab-testing.md) і [Visual profile](../../../../skills/engineering-compass/workflow/tasks/design/visual-profile.md). Переходи до умов формального етапу з індексу, дослідження та архітектурного планування мають зберегти і вступні обмеження, і шлях до деталей. Розрив посилання на секцію має виявлятися окремо від перевірки існування файла.

## 5. Дані, які можна відновити точно

[Каталог](../../../../skills/engineering-compass/rules/ui/pattern-catalog.yaml) містить 95 архетипів екрана, 18 патернів компонування та навігації й 18 патернів взаємодії. Наявна політика вимагає розглянути всі три групи. Категорія продукту не визначає пріоритет, вибір чи розв’язання нічиєї.

**Пропозиція для збірки.** Залишити YAML єдиним джерелом. Під час збірки в пам’яті вивести компактне представлення для вибору кандидатів. Наведений нижче шаблон додається перед трьома групами. Він не входить до чинної схеми. Заміна допустима тільки при точній рівності відновленого запису вихідному. Усі непідтримані форми зберігаються дослівно.

```yaml
research_seed_template:
  kind: research_seed
  entry: "layout_navigation_patterns ⇒ name, otherwise upper(id)"
  prefixes:
    working_label_from_research: "Working label"
    established_term_from_research: "Established term"
  description: "{prefix} recorded in the initial web UI archetype research. Candidate context: {problems[0]}. Applicability discriminator: {prerequisites[0]}."
  search_terms: ["{name}", "{problems[0]}"]
```

У 129 випадках достатньо подати перший запис у такій формі.

```yaml
    sources:
      - derive: research_seed
```

У `d05` і `l08` пошукові фрази задано вручну. Обидва записи збережені дослівно. Так само збережені всі дев’ять джерел типу `implementation_reference`. Вхід і результат відновлення порівняно за значеннями YAML та байтами UTF-8. Для цієї ревізії вихідні 113 844 байти відновлено повністю. Тестове компактне представлення займає 69 419 байтів, з урахуванням шаблону і 129 маркерів. Після нормалізації пробілів обсяг становить 62 074 замість 103 421 символу.

Для робочої системи є дві різні можливості.

- **Без зміни чинного читання.** Перед застосуванням розгорнути весь каталог. Економія обсягу в контексті дорівнює нулю. Постачання обох форм навіть збільшить розмір пакета.
- **За окремої зміни контракту читання.** На етапі вибору прочитати повне компактне представлення трьох груп. Для пошуку джерел та обґрунтування отримати розгорнуті дані конкретних кандидатів через точний пошук за ID у канонічному YAML. Якщо засіб читання недоступний, версії розійшлися чи доказу бракує, звернутися до повного оригіналу. Враховувати всі дочитування у вартості. Для невідомої форми зберігати весь запис без автоматичного виправлення.

Для прикладу, якщо після компактного представлення доведеться прочитати увесь оригінал, лише дані займуть 165 495 символів. Повне читання одразу дешевше. За наявності обох режимів обирати повний файл відразу для Setup, перевірки джерел усього каталогу або завдання, якому гарантовано потрібні всі точні записи.

## 6. Вартість маршруту

В усіх оцінках символи Unicode рахуються після згортання пробільних послідовностей до одного пробілу та відкидання пробілів на краях кожного файла. Враховуються повні файли з карти та відповідної частини rules. Решту Workflow, відповіді, інструменти, інші предметні гілки і токени моделі не включено. Оцінки не додаються до 118 попередніх редакторських пропозицій.

| Вибрана частина | Поточна | Варіант | Зміна |
| --- | ---: | ---: | ---: |
| LLM Wiki · 6 повних force | 104 756 | 93 278 | −11,0% |
| UI · тільки сфера | 21 300 | 13 169 | −38,2% |
| UI · порівняння і профіль | 21 300 | 16 987 | −20,2% |
| UI · формальні критерії | 21 300 | 16 293 | −23,5% |
| UI · добір патернів | 124 721 | 75 243 | −39,7% |
| UI · усі блоки з добором | 124 721 | 82 185 | −34,1% |
| UI · усі блоки без каталогу | 21 300 | 20 111 | −5,6% |

Лише перший рядок базується на спостережених читаннях. Для нього підставлено розміри чернеток у незмінний набір шляхів. Усі інші рядки є прикладами вибору частин UI, а не прогнозами сукупного контексту сесії. Для двох варіантів із каталогом враховано тільки етап добору до читання точних джерел. Додаткові витрати залежать від кандидатів і способу доступу.

### Що перевіряти перед зміною

1. **Маршрутизація.** Порівняти очікуваний вибір і фактичні читання в окремих та складених випадках. Для кожного маршруту визначити обов’язкові та зайві читання, порядок, повтори й прямі входи. Наприклад, зміна JSDoc із впливом на тип і суто редакційна зміна мають різні наслідки. Використати [набір запитів](../../../../tests/inputs/workflow-requests.yaml) і [трасування читань](../../../../tests/workflow_read_trace.py), включно з окремим порядком UI-каталогу.
2. **Доступність.** Перевірити наявність усіх передумов після передачі іншому виконавцю й втрати контексту. За відсутності потрібного правила відновити його від власника. Setup повинен знаходити всі гілки. Звірити секції, прямі посилання, згенеровані ресурси, доставлений набір і [перевірки структури](../../../../tests/test_workflow_structure.py).
3. **Зміст.** Зберегти Invariant, Default, Contextual choice, вихідні обмеження та допустимі винятки. Перевірити вибір бази після редагування варіанта, незакрите дослідження перед Lo-fi, локальне виправлення фокусу, спробу повторного запису після тайм-ауту. Для кожного випадку перевірити реакцію, зайві вимоги та пропущені заборони.
4. **Дані.** Порівняти відновлення з оригіналом. Додати контрольну зміну однієї нестандартної пошукової фрази. Перевірити точні джерела, кілька кандидатів, один, жодного й заміну лише категорії продукту. Порівняти з незалежними очікуваннями, врахувати всі дочитування.
5. **Вартість.** Лише після перевірки якості порівняти фактичні вхідні токени, кількість раундів читання й час на тих самих задачах. Окремо для холодного входу, повторного запиту й зміни виконавця. Відокремити пропуск активації від економії. Для відмови від експерименту зберегти цілісний вихідний набір поточної ревізії.

Зараз перевірено склад файлів, відбитки джерел, розміри варіантів, перелік посилань на 11 доменів та відновлення YAML у пам’яті. Поведінку агента на нових маршрутах, доставку пакета та фактичну економію токенів не перевірено. Правила й процес обслуговування залишаються [чинними](../../../../maintenance.md).
