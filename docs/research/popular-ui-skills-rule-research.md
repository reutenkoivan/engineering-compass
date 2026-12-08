# Популярні UI-скіли та можливі доповнення Compass

## Межі й критерії дослідження

Станом на 7 грудня 2026 року перевірено 17 унікальних скілів у двох напрямах. Це дизайн і компоненти, а також доступність і браузерні перевірки. До вибірки увійшли популярні скіли з каталогу та нішеві джерела для звірки окремих тверджень. Один скіл разом із його довідниками рахувався як один матеріал. Загалом у дослідженні наведено 34 окремі сторінки першоджерел і технічних специфікацій та 17 сторінок каталогу для добору джерел і показників популярності. Встановлення в каталозі й зірки репозиторію — різні показники. Користь практики оцінено за її змістом. [Skills.sh — Design & UI](https://www.skills.sh/topic/design)

Відібрано 16 практик. Для рейтингу оцінено наслідок дефекту для користувача від 0 до 3, прогалину відносно чинного Compass і погодженого плану від 0 до 2 та переносимість між продуктами чи стеками від 0 до 2. Вищий бал дає вищий пріоритет, а рівні бали означають близьку користь. У кожному пункті є конкретний сценарій перевірки. Це авторські оцінки для відбору. Порівняльні прогони продуктів за ними ще не виконувалися. [Рейтинг кандидатів](popular-ui-skills-rule-ranking.md) · [Чинний план](../plans/engineering-compass-workflow-practices-business-basis.md)

У плані вже є №7 про наслідок UI-дефекту, №39 про головний акцент, №57 про порівняння Lo-fi, №63 про ціль під час анімації, №64 про системи письма й №65 про референси. Для кожної близької пропозиції нижче виділено додаткову перевірювану властивість. [Бізнес-підстава для шести UI-практик](../plans/engineering-compass-ui-evidence-practices-business-basis.md)

## Дизайн і компоненти

Зіставлення проведено з Compass `f1f3fe1`, рейтингом практик і планом сорока включень від 7 грудня 2026 року. Оцінка новизни враховує і чинні правила, і вже прийняті напрямки. Критерії приймання нижче описують умовні приклади для майбутнього планування. [Поточний план](../plans/engineering-compass-workflow-practices-business-basis.md) · [Рейтинг практик](engineering-compass-practice-ranking.md) · [UI у Compass](../../skills/engineering-compass/rules/ui.md)

### Матеріали

У цій частині розглянуто сім окремих скілів. Кількість встановлень — округлений показник, який відображав skills.sh під час перевірки 7 грудня 2026 року. Документи, на які посилається скіл, входять до того самого матеріалу.

- `anthropics/skills/frontend-design` · **1,2 млн**. [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) · [skills.sh](https://www.skills.sh/anthropics/skills/frontend-design)
- `pbakaus/impeccable/impeccable` · **466,9 тис.**. [SKILL.md](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/SKILL.md) · [skills.sh](https://www.skills.sh/pbakaus/impeccable/impeccable)
- `shadcn-ui/ui/shadcn` · **175,3 тис.**. [SKILL.md](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md) · [skills.sh](https://www.skills.sh/shadcn-ui/ui/shadcn)
- `primer/react/style-guide` · запис із кількістю встановлень skills.sh не підтверджено, репозиторій мав близько **3,9 тис. зірок GitHub**. Це скіл авторів Primer для роботи над компонентами бібліотеки. [SKILL.md](https://github.com/primer/react/blob/a63993c7406f4fc0cfad05e45d1da87ddb5d0715/.agents/skills/style-guide/SKILL.md) · [Репозиторій Primer React](https://github.com/primer/react)
- `vercel-labs/agent-skills/vercel-composition-patterns` · **494,3 тис.**. [SKILL.md](https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md) · [skills.sh](https://www.skills.sh/vercel-labs/agent-skills/vercel-composition-patterns)
- `emilkowalski/skills/emil-design-eng` · **516,2 тис.**. [SKILL.md](https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md) · [skills.sh](https://www.skills.sh/emilkowalski/skills/emil-design-eng)
- `nextlevelbuilder/ui-ux-pro-max-skill/ui-ux-pro-max` · **496,0 тис.**. [SKILL.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md) · [skills.sh](https://www.skills.sh/nextlevelbuilder/ui-ux-pro-max-skill/ui-ux-pro-max)

### Кандидати до Compass

#### Показувати варіанти й стани примітива поруч

Під час зміни спільних стилів примітива shadcn пропонує зафіксувати потрібні візуальні стани й показати їх поруч із підтримуваними варіантами. Для складеного компонента достатньо типового прикладу і випадків, на які впливає зміна. Compass уже задає критерії Hi-fi для екранів і розрізняє візуальний та поведінковий докази. Матриця дає окремий спосіб побачити, що спільна зміна розійшлася між варіантами одного компонента. Доречний приклад у `ui/design-system.md` може використовувати наявний каталог компонентів або інший чинний формат візуальних прикладів. [shadcn — Components: Tiers and Block Anatomy](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/design-system-page.md#components-tiers-and-block-anatomy) · [Критерії Compass](../../skills/engineering-compass/rules/ui/design-system.md#research-and-visual-review-criteria) · [UI verification](../../skills/engineering-compass/rules/ui/verification.md)

**Приймання.** Після зміни спільного стилю кнопки в темній темі поруч видно основний, другорядний і небезпечний варіанти в застосовних звичайному, фокусованому та недоступному станах. На прикладах можна помітити, що рамка фокуса зникла лише в одному варіанті. Для заяви про отримання фокуса потрібна окрема клавіатурна дія в цільовому середовищі. [shadcn — States Without Interaction](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/design-system-page.md#states-without-interaction) · [UI verification](../../skills/engineering-compass/rules/ui/verification.md)

#### Визначати пріоритет і порядок на спільному елементі

Коли підтримуваний інтерфейс компонента дозволяє власнику й споживачу задавати властивість або обробник для того самого елемента, явно визначити, хто контролює значення, як поєднуються обробники й що означає скасування події. Захищений атрибут, від якого залежить гарантія компонента, має залишатися під контролем його власника, а підтримуваний інтерфейс має це відображати. Compass уже визначає пріоритет для стилізації та залишає семантичні дії за власником. Приклад Primer застосовує ці принципи до конфлікту атрибутів і до послідовності двох обробників. Конкретний порядок Primer залежить від його контракту. Місце для прикладу в Compass — `ui/platform-interaction.md` з посиланням на `ui/styling-contracts.md`. [Primer — Merge shared props intentionally](https://github.com/primer/react/blob/a63993c7406f4fc0cfad05e45d1da87ddb5d0715/contributor-docs/style.md#merge-shared-props-intentionally) · [Platform interaction](../../skills/engineering-compass/rules/ui/platform-interaction.md#platform-actions-and-accessible-interaction) · [Styling contracts](../../skills/engineering-compass/rules/ui/styling-contracts.md)

**Приймання.** Для кнопки, яка має відкривати меню всередині форми, передбачено власний `type="button"`, опційний обробник споживача і визначену умову його виклику. Перевірка підтверджує, що підтримувана конфігурація відкриває меню без відправлення форми. Випадок зі скасуванням події та випадок без скасування показують передбачену контрактом послідовність і кількість викликів. [Приклад Primer](https://github.com/primer/react/blob/a63993c7406f4fc0cfad05e45d1da87ddb5d0715/contributor-docs/style.md#merge-shared-props-intentionally)

#### Переглядати фактичні зміни перед оновленням скопійованого компонента

Коли проєкт зберігає вихідний код компонента з реєстру й має локальні правки, shadcn спочатку показує, які файли зачепить оновлення, а потім порівнює вхідні зміни з локальним кодом для кожного файла. Переносити цей прийом варто як приклад у правилах збереження гарантій для скопійованого коду. Цінність прийому полягає у зв’язку фактичного переліку змін із тим, що треба зберегти. Вибір команди залежить від інструментів проєкту. [shadcn — Updating Components](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md#updating-components) · [Refactoring preservation](../../skills/engineering-compass/rules/refactoring/preservation.md#establish-the-baseline-and-preservation-target)

**Приймання.** Оновлення діалогу зачіпає компонент і спільні стилі. Попередній перегляд виявляє обидва файли, а зіставлення — локальну зміну повернення фокуса. Після злиття відтворюються і виправлена зовнішнім оновленням поведінка, і локальний сценарій повернення фокуса. [shadcn — Updating Components](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md#updating-components) · [Доказ збереження у Compass](../../skills/engineering-compass/rules/refactoring/preservation.md#verify-preservation-on-the-candidate)

#### Встановлювати чинне оформлення за реалізацією, коли профіль відсутній

Для доповнення наявного інтерфейсу Impeccable пропонує взяти за основу послідовне оформлення, яке вже підтримують екрани, токени, компоненти й ресурси, навіть коли окремого опису немає. Compass уже починає з інвентаризації, враховує чинний профіль і розрізняє спостереження та затверджений намір. Приклад у `ui/design-system.md` може показати, як за відсутності канонічного опису перевірити застосовність наявного патерна й обмежити висновок конкретною поверхнею. [Impeccable — Decide what is already true](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/new-work.md#1-decide-what-is-already-true) · [Обсяг роботи в Compass](../../skills/engineering-compass/rules/ui/design-system.md#choose-the-scope) · [Інвентаризація](../../skills/engineering-compass/workflow/design-systems.md#initial-setup)

**Приймання.** Перед додаванням стану помилки зіставити сусідній екран і діючі токени та компонент повідомлення. Якщо реалізація послідовно використовує спільний патерн, застосувати його локально. Якщо два чинні приклади суперечать один одному, зафіксувати невизначеність і встановити підставу вибору до того, як проголошувати спільне правило. [Impeccable — Extend an existing surface](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/new-work.md#extend-an-existing-surface) · [Власники спільних рішень](../../skills/engineering-compass/rules/ui/design-system.md#shared-decisions-at-handoff)

#### Перевіряти, яке значення передає візуальна структура

Anthropic та Impeccable використовують порядкові номери там, де послідовність важлива для читача. Ілюстративний приклад у `ui/design-system.md` допоможе відрізнити номери кроків у продукті від візуального оформлення рівноправних блоків. Impeccable додає окремий критерій для заголовка між групами. Відступ має візуально пов’язувати заголовок із групою, яку він називає. Погоджена ієрархія та локальні правила оформлення задають конкретне рішення. Практика №39 у плані стосується добору матеріалу для головного акценту та достовірності заяв. [Anthropic — Design principles](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#design-principles) · [Impeccable — Craft floor](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/craft-floor.md#verify) · [Visual profile criteria](../../skills/engineering-compass/rules/ui/design-system.md#visual-profile-criteria) · [Практика №39](../plans/engineering-compass-ui-evidence-practices-business-basis.md#39--пояснювати-головну-задачу-через-візуальний-акцент)

**Приймання.** У парі прикладів номери допомагають пройти три обов’язкові кроки імпорту, а незалежні способи імпорту визначаються назвами й можуть мінятися місцями. У щільній композиції заголовок на підтримуваній вузькій ширині залишається візуально пов’язаним зі своєю групою. Нумерація кадрів у матеріалах Lo-fi служить навігації під час рев’ю. [Anthropic — Design principles](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#design-principles) · [Візуальні ітерації Compass](../../skills/engineering-compass/workflow/design-systems.md#visual-iterations)

#### Прив’язувати рух спливної панелі до фактичної точки відкриття

Якщо рух прив’язаної до кнопки панелі має пояснювати, звідки вона відкрилася, початок масштабування має відповідати положенню кнопки відносно фактичного місця панелі. Порада Emil Kowalski дає конкретний приклад до критеріїв руху Compass. У №63 прийнято іншу перевірку — стабільність цілі введення під час руху. Тестова ситуація зі зміною розташування біля краю екрана є запропонованим застосуванням принципу. [Emil — Make popovers origin-aware](https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md#make-popovers-origin-aware) · [Рух у профілі Compass](../../skills/engineering-compass/rules/ui/design-system.md#visual-profile-criteria) · [Практика №63](../plans/engineering-compass-ui-evidence-practices-business-basis.md#63--перевіряти-чи-анімація-зберігає-ціль-введення)

**Приймання.** За достатньої ширини панель відкривається з одного боку кнопки, а біля краю області перегляду бібліотека розміщує її з іншого. У двох випадках початковий кадр руху відповідає актуальному краю біля кнопки. У режимі зменшеного руху панель зберігає той самий зміст і дії. Доречний випадок для прикладу в `ui/design-system.md`. [Emil — Make popovers origin-aware](https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md#make-popovers-origin-aware) · [UI verification](../../skills/engineering-compass/rules/ui/verification.md)

### Перетини з чинними рішеннями

- Vercel і Primer радять названі варіанти, явний інтерфейс стану й композицію замість множення режимів одного компонента. Compass уже відділяє дані й доступність, зовнішній вигляд і заміну дочірньої реалізації, а також визначає власника стану. `ReactNode`, React Context, складені React-компоненти, правила типізації пропсів і React 19 належать до настанов відповідного стеку. Встановлення різної поведінки варіантів залишає підставу для різних власників. [Vercel — Composition Patterns](https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md) · [Primer — Component Prop Types](https://github.com/primer/react/blob/a63993c7406f4fc0cfad05e45d1da87ddb5d0715/.agents/skills/style-guide/docs/component-prop-types.md) · [UI composition](../../skills/engineering-compass/rules/ui/composition.md) · [Slot composition](../../skills/engineering-compass/rules/ui/customization.md)
- Рекомендація шукати локальні компоненти й семантичні токени, перш ніж додавати власні, відповідає чинному правилу вибору обсягу. Генератор `ui-ux-pro-max` і його `MASTER.md` із винятками для сторінок дають один можливий формат ведення профілю. Compass уже має канонічного власника профілю, визначає обсяг локальних винятків і вимагає обирати патерн за задачею. Результат пошуку за категорією продукту можна розглядати як кандидат джерела за чинною політикою каталогу і №65. [shadcn — Principles](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md#principles) · [UI UX Pro Max — Persist Design System](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill#persist-design-system-master--overrides-pattern) · [Design systems](../../skills/engineering-compass/rules/ui/design-system.md#choose-the-scope) · [Практика №65](../plans/engineering-compass-ui-evidence-practices-business-basis.md#65--посилатися-на-точний-варіант-або-контракт-референсу)
- Вибір головного акценту за змістом у Anthropic перетинається з №39. Impeccable добирає глибину виразності за призначенням конкретної поверхні, а Compass уже вимагає пов’язати візуальні риси з її задачею. Незалежність і критерії варіантів Lo-fi мають підставу у №53 і №57. Числові пороги довжини рядка, частоти появи анімації та списки небажаних стилістичних прийомів варто читати в контексті конкретного профілю і задачі. [Anthropic — Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) · [Impeccable — Modes](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/SKILL.md#modes) · [Emil — The Animation Decision Framework](https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md#the-animation-decision-framework) · [Візуальний профіль](../../skills/engineering-compass/rules/ui/design-system.md#visual-profile-criteria) · [План включень](../plans/engineering-compass-workflow-practices-business-basis.md)

## Доступність і браузерні перевірки

### Матеріали

- `vercel-labs/agent-skills/web-design-guidelines` · **953,0 тис. встановлень**. Окремі правила для клавіатури, форм і навігації. [Першоджерело](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) · [skills.sh](https://www.skills.sh/vercel-labs/agent-skills/web-design-guidelines)
- `vercel-labs/agent-skills/vercel-react-best-practices` · **967,5 тис. встановлень**. Приклад дорогого рендера під час введення. Критерії часткових залежностей уже має №45. [Першоджерело](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) · [skills.sh](https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices)
- `microsoft/playwright-cli/playwright-cli` · **238,8 тис. встановлень**. Засіб спостереження. Вища підстава для тверджень про готовність і навігацію міститься в документації Playwright. [Першоджерело](https://github.com/microsoft/playwright-cli/blob/main/skills/playwright-cli/SKILL.md) · [skills.sh](https://www.skills.sh/microsoft/playwright-cli/playwright-cli)
- `anthropics/skills/webapp-testing` · **225,8 тис. встановлень**. Дає браузерні сценарії та потребує звірки поради про `networkidle`. [Першоджерело](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) · [skills.sh](https://www.skills.sh/anthropics/skills/webapp-testing)
- `cloudflare/skills/web-perf` · **148,8 тис. встановлень**. Описує спостереження зсувів компонування через трасу. [Першоджерело](https://github.com/cloudflare/skills/blob/main/skills/web-perf/SKILL.md) · [skills.sh](https://www.skills.sh/cloudflare/skills/web-perf)
- `wshobson/agents/accessibility-compliance` · **16,0 тис. встановлень**. Підтверджує доцільність перевірки повідомлень, клавіатури та реальних станів. [Першоджерело](https://github.com/wshobson/agents/blob/main/plugins/ui-design/skills/accessibility-compliance/SKILL.md) · [skills.sh](https://www.skills.sh/wshobson/agents/accessibility-compliance)
- `vercel-labs/agent-browser/modern-web-guidance` · **144 встановлень**. Нішеве доповнення для перевірки зсуву та реальної поведінки. Намір приймати окреме рішення за одним лабораторним порогом не переноситься. [Першоджерело](https://github.com/vercel-labs/agent-browser/blob/main/skill-data/modern-web-guidance/SKILL.md) · [skills.sh](https://www.skills.sh/vercel-labs/agent-browser/modern-web-guidance)
- `neha/check-fix-accessibility/check-fix-accessibility` · **81 встановлень**. Нішеве зіставлення підходів. Із загального аудиту не виводиться окреме правило Compass. [Першоджерело](https://github.com/neha/check-fix-accessibility/blob/main/check-fix-accessibility/SKILL.md) · [skills.sh](https://www.skills.sh/neha/check-fix-accessibility/check-fix-accessibility)
- `microsoft/hve-core/accessibility` · **62 встановлень**. Нішеве джерело для моделі доказу озвучення і поведінки фокуса. [Першоджерело](https://github.com/microsoft/hve-core/blob/main/.github/skills/accessibility/accessibility/SKILL.md) · [skills.sh](https://www.skills.sh/microsoft/hve-core/accessibility)
- `microsoft/cat-agent-skills/browser-uat-analyst` · **34 встановлень**. Нішевий UAT. Стани виконання і прогалини вже охоплює Compass. [Першоджерело](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/browser-uat-analyst/SKILL.md) · [skills.sh](https://www.skills.sh/microsoft/cat-agent-skills/browser-uat-analyst)

### Кандидати до Compass

#### Перевіряти фокус під липкими панелями та накладками

Чинний №7 фіксує наслідок втрати або переходу фокуса після помилки. Тут фокус може бути технічно правильним, а ціль повністю схована від людини. Для проєктів, що посилаються на WCAG 2.2, мінімум 2.4.11 стосується повного перекриття. Ступінь потрібної видимості визначає контракт поверхні. [Vercel · Focus States](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md#focus-states) · [W3C · Focus Not Obscured](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)

**Приймання.** Пройти `Tab` / `Shift+Tab` на вузькій ширині й за підтримуваного збільшення. Фіксована панель не приховує активну ціль, а користувач бачить, яку дію виконає.

#### Давати альтернативу перетягуванню одним вказівником

Каталог уже вимагає клавіатурно еквівалентні дії для відповідного патерну. Клавіатура може бути недоступною користувачу, який працює лише перемикачем або вказівником. Сценарій потрібен для дії, в якій перетягування є способом виконання, а не суттю задачі. Сфера WCAG 2.5.7 має винятки для істотного руху й поведінки, яку визначає сам браузер. [Vercel · Touch and Interaction](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md#touch--interaction) · [W3C · Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)

**Приймання.** Перемістити картку в іншу колонку двома натисканнями через «Перемістити» та окремо клавіатурою. Для дозволеного й недозволеного перенесення звірити результат і повідомлення.

#### Перевіряти озвучення важливого статусу без перенесення фокуса

Компоновка й мапи станів визначають зворотний зв’язок, а №7 стосується відтворюваної знахідки. Прогалина полягає у різниці між видимим toast, його семантикою в дереві доступності та тим, що людина фактично чує. Жоден універсальний режим `aria-live` для всіх повідомлень не потрібний. Наприклад, помилка, яка переводить фокус на окремий діалог, має інший шлях доказу. [Microsoft · Accessibility](https://github.com/microsoft/hve-core/blob/main/.github/skills/accessibility/accessibility/SKILL.md) · [W3C · Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)

**Приймання.** Після асинхронного збереження звірити семантику статусу й текст. Якщо заявлено фактичне озвучення, почути його у відповідній комбінації браузера й читача екрана та звірити, що фокус не перескочив.

#### Перевіряти першу дію, коли інтерфейс уже видно

Скіл Anthropic привертає увагу до динамічного UI, але радить `networkidle` як загальну готовність. Це суперечить рекомендації Playwright перевіряти результат через твердження про стан. Доречна пара проб. Перша перевіряє ранню дію за затриманого коду. Друга перевіряє очікуваний результат, коли UI готовий, навіть якщо фонові запити тривають. [Anthropic · Webapp Testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) · [Playwright · Hydration](https://playwright.dev/docs/navigations#hydration) · [Playwright · waitForLoadState](https://playwright.dev/docs/api/class-page#page-wait-for-load-state)

**Приймання.** Затримати клієнтські ресурси й виконати першу видиму дію. Вона або дає очікуваний результат один раз, або її стан до готовності явно недоступний. Введене значення не губиться при підключенні клієнтської логіки.

#### Перевіряти вставлення й автозаповнення у вході та перевірочних кодах

Чинний UI-контракт розглядає ролі, стани та способи введення. Розділені поля з візуально правильним числом комірок можуть зберегти лише першу вставлену цифру. Передбачене контрактом ручне введення, вставлення і браузерне автозаповнення мають зводитися до одного смислового значення за збережених обмежень входу. [Vercel · Forms](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md#forms) · [W3C · Accessible Authentication](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)

**Приймання.** З тестовими значеннями вставити повний код і перевірити автозаповнення у підтримуваному браузері. Значення доходить до того самого валідатора без ручної транскрипції між полями.

#### Відновлювати погоджений стан екрана через посилання й історію

Поширювати лише стан, що входить до підтримуваного контракту посилання. Точність історії варто визначити за семантичними переходами, щоб одна операція пошуку не створювала надлишкового числа кроків Назад. Звичайне відновлення маршруту і BFCache мають різні технічні умови. Для BFCache прямий висновок зі звичайного прогону Playwright недостатній. [Vercel · Navigation & State](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md#navigation--state) · [Playwright · Navigations](https://playwright.dev/docs/navigations)

**Приймання.** Зберегти посилання на вибраний звіт і фільтр, відкрити в новій вкладці, змінити пошук і перевірити Back/Forward. Приватні дані й чернетки мають окрему політику збереження.

#### Визначати долю чернетки на реальних шляхах виходу

Причиною перегляду має бути реальна втрата роботи або сумнів щодо виходу. Доступні механізми залежать від контракту проєкту, наприклад збереження чернетки або підтвердження втрати. Операційні властивості браузерного діалогу перевіряються в підтримуваному середовищі, а окремий механізм для кожної форми не випливає. [Vercel · Forms](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md#forms)

**Приймання.** З однакового початкового запису пройти вихід із чистої форми, вихід після зміни та повернення. Звірити погоджений результат щодо збереження, скасування й фокуса.

#### Позначати, коли видимі результати відстають від поточного вводу

Прийнятий №45 стосується порядку запуску за фактичними залежностями. Цей випадок про те, що читає й може активувати користувач, поки вводить новий запит. Власник UI визначає, чи старий результат лишається доступним, як позначено стан і що означає дія на ньому. Механізм із React є прикладом реалізації. [Vercel · Deferred value](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/rules/rerender-use-deferred-value.md) · [React · Indicating stale content](https://react.dev/reference/react/useDeferredValue#indicating-that-the-content-is-stale)

**Приймання.** Швидко змінити запит A на B за повільної обробки. Ввід реагує одразу, попередній результат має видимий статус, а старе завершення не видається за результат B.

#### Випробувати зсув активної області при пізньому контенті

Важливий наслідок у сценарії — пропущена або випадково активована дія. Трасування в лабораторії локалізує причину. Сукупний CLS без дії сам по собі не встановлює цей наслідок. Відкинутий №40 про загальне зіставлення лабораторного й польового ефекту тут не потрібен. [Cloudflare · Web Perf](https://github.com/cloudflare/skills/blob/main/skills/web-perf/SKILL.md) · [Vercel · Modern Web Guidance](https://github.com/vercel-labs/agent-browser/blob/main/skill-data/modern-web-guidance/SKILL.md) · [web.dev · Optimize CLS](https://web.dev/articles/optimize-cls)

**Приймання.** Затримати ресурс над основною дією на вузькій ширині й відтворити перехід. Встановити фактичний зсув і чи зберіг користувач доступ до очікуваної цілі.

#### Доводити фактичне скасування, якщо UI обіцяє «Повернути»

Ідею підтвердження чи Undo доповнює чинний власник External effects, бо повернення рядка на екран саме по собі не встановлює відновлення запису. Для незворотного ефекту доречний інший погоджений шлях, наприклад підтвердження перед виконанням. №19 про відкіт релізу має інший суб’єкт. [Vercel · Navigation & State](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md#navigation--state)

**Приймання.** Видалити елемент і скасувати в підтримуваному вікні. Звірити його появу після перечитування даних та підтвердження зовнішнього стану, якщо операція його зачіпає. Пройти спробу після спливу строку.

### Межі перенесення

- Playwright має власні правила про придатність спостереження. Звичайний браузерний результат може довести готовність окремої дії, а запис у дереві доступності — її ролі й властивості. Фактичний текст, який почула людина, потребує відповідної перевірки допоміжною технологією. Додавати обов’язкові сканери для кожної правки з цього не випливає. [UI verification](../../skills/engineering-compass/rules/ui/verification.md) · [Microsoft · Accessibility](https://github.com/microsoft/hve-core/blob/main/.github/skills/accessibility/accessibility/SKILL.md) · [Playwright · API](https://playwright.dev/docs/api/class-page#page-wait-for-load-state)
- Конкретні CSS-властивості, правила стилю, пороги та оптимізаційні API лишаються рекомендаціями платформи або профілю. Якщо рішення спирається на числову ціль, застосовується прийнятий бюджет і потрібний спосіб вимірювання. Для прикладу зі зсувом області введення спостерігають саме дію користувача в підтримуваному середовищі. [Performance у Compass](../../skills/engineering-compass/rules/code/performance.md) · [web.dev · Optimize CLS](https://web.dev/articles/optimize-cls)
- Загальні вимоги до нативної семантики, видимого фокуса, підтримки зменшеного руху, перевірки в браузері та прив’язки трас CI уже мають власників. Вимога зберігати ті самі послідовні докази застосовується й до нових прикладів. [Platform interaction](../../skills/engineering-compass/rules/ui/platform-interaction.md) · [Design systems](../../skills/engineering-compass/rules/ui/design-system.md#visual-profile-criteria) · [План №51 і №63](../plans/engineering-compass-workflow-practices-business-basis.md)

## Перший набір для розгляду

Найвищий пріоритет мають п’ять практик. Вони охоплюють перекритий фокус, альтернативу перетягуванню, озвучення статусу, першу дію під час завантаження та конфлікт на межі спільного компонента. Для них достатньо предметних прикладів у чинних власників. Наступні за балом пропозиції варто оцінювати за наявності відповідного продуктового сценарію, наприклад швидкого пошуку, спільного посилання чи локальної копії компонента. [Рейтинг кандидатів](popular-ui-skills-rule-ranking.md)
