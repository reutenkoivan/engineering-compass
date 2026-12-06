# Захист випуску Engineering Compass у GitHub

Редакція **R1**, 6 грудня 2026 року. Пропозиція на погодження для
`reutenkoivan/engineering-compass` (repository ID `1469851372`). Обсяг охоплює
налаштування GitHub, службові ідентичності, обмеження їхніх операцій і репетицію
перед першим злиттям, яке змінює `PACKAGE`.
[Погоджений порядок упровадження](../research/engineering-compass-structure-audit.md#порядок-впровадження-й-приймання-кандидата)

## Встановлений стан

Репозиторій публічний, `main` є гілкою за замовчуванням. За відповідями GitHub API
`reutenkoivan` (user ID `37533785`) є єдиним прямим адміністратором у списку
collaborators. Deploy keys відсутні. Ruleset `27989950` забороняє видалення
й non-fast-forward для `main` і `release`. Ruleset `27989952` вимагає PR і
актуальну базу з `Validate plugin` від GitHub Actions App `15368`. Обов’язкових
людських GitHub reviews немає. Дозволені merge, squash і rebase. Auto-merge
вимкнено. За замовчуванням `GITHUB_TOKEN` має read, однак дві чинні release
workflow мають job з явним `contents: write`. Перелік установок сторонніх Apps
залишається предметом перевірки власником в `Settings → Integrations` перед
активацією. [Репозиторій і rulesets](https://github.com/reutenkoivan/engineering-compass/rules) ·
[Чинна публікація](https://github.com/reutenkoivan/engineering-compass/blob/4e9cc37fac22a967d9328980027126fd7da8cfcd/.github/workflows/plugin-release.yml) ·
[Чинна доставка](https://github.com/reutenkoivan/engineering-compass/blob/4e9cc37fac22a967d9328980027126fd7da8cfcd/.github/workflows/release-channel.yml)

## Цільові налаштування GitHub

| Ref або налаштування | Правило й дозволений виконавець |
| --- | --- |
| `refs/heads/main` · історія | Зберегти частину ruleset `27989950` для `main`. Заборонити видалення і non-fast-forward без bypass. |
| `refs/heads/main` · право оновлення | Додати окремий активний ruleset з `Restrict updates`. Єдиний bypass — GitHub App `ec-merge` у режимі `pull_request`. Прямий push цього App також має бути відхилений у репетиції. |
| `refs/heads/main` · вимоги до PR | У ruleset `27989952` лишити PR і строгий режим актуальної бази. Єдиний метод — merge commit. Два обов’язкові результати: `Validate plugin` з integration ID `15368` і `Compass release gate` від App `ec-gate`. Bypass порожній. Зберегти native review count `0` та чинне налаштування `require_extra_approval_for_unattributed_changes`. Погодження власника потрібне в захищеному записі переходу. |
| Інші гілки | Окремий ruleset `~ALL` з винятками точних `refs/heads/main` і `refs/heads/release`. Увімкнути `Restrict creations` і `Restrict updates`. Дозволити `reutenkoivan` як єдиному Repository admin створювати й оновлювати власні гілки. Учасники працюють у forks і відкривають PR. Перевірити вкладену назву на кшталт `refs/heads/codex/probe` та PR, перенацілений на неї. |
| `refs/heads/release` | Окремий `Restrict updates` з bypass `always` тільки для App `ec-deliver`. Окремий чинний захист від видалення й non-fast-forward без bypass. Доставка й відкат додають новий fast-forward commit. Канал уже існує. |
| `refs/tags/v*` | Два rulesets. `Restrict creations` з bypass `always` тільки для `ec-publish`. Окремо `Restrict updates` і `Restrict deletions` без bypass. Сервіс створює лише погоджений тег формату `vMAJOR.MINOR.PATCH` для точного допущеного SHA. |
| Репозиторій | Залишити merge commit увімкненим, вимкнути squash/rebase й auto-merge. Merge queue і linear history для `main` не вмикати. Залишити видалення head-гілки після merge, якщо позитивна репетиція підтвердить його для наявної практики без додаткових повноважень `ec-merge`. |
| GitHub Actions | `GITHUB_TOKEN` за замовчуванням read, право створювати й схвалювати PR вимкнене. Нові job у публічному репозиторії отримують тільки потрібні права читання. Перевірка PR запускається на `pull_request` із write/secrets недоступними для fork-коду. Увімкнути вимогу pin actions до повного SHA після перевірки нових workflow. |
| GitHub Releases | Увімкнути immutable releases для майбутніх релізів. Спочатку створити чернетку й долучити підписаний доказ, потім публікувати. GitHub фіксує тег і assets після публікації, а право редагувати чернетки й частину метаданих лишається в довіреній межі. |

GitHub накладає rulesets один на один. Саме тому право App оновити `main` через
PR і вимоги до того PR задані різними rulesets. Нативна підтримка цієї комбінації
з конкретними Apps є умовою репетиції. [Агрегація rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) ·
[Параметри правил і джерела статусів](https://docs.github.com/en/rest/repos/rules#create-a-repository-ruleset) ·
[Immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases)

## Ідентичності й дозволи

Реєстрації Apps приватні, власник `reutenkoivan`, установка тільки на вказаний
репозиторій. Усі Apps мають автоматичний `Metadata: read`. Порожні дозволи
відключені. Назви в таблиці позначають запропоновані реєстрації. Виданий
`app_id` використовується в ruleset і джерелі статусу. `installation_id`
використовується для токена. Обидва ID й виділені права звіряє власник перед
активацією. [Дозволи GitHub Apps](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/choosing-permissions-for-a-github-app) ·
[Обмеження installation token](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app)

| Ідентичність | Мінімальні права GitHub | Операція в захищеному сервісі |
| --- | --- | --- |
| **`reutenkoivan`** | Чинний owner/admin публічного репозиторію, власник Apps і приватного контрольного репозиторію. Єдиний довірений людський обліковий запис. | Погодження точного переходу, зміни політики й відновлення. Нативно може змінювати налаштування й Release, тому входить до довіреної межі. Адміністративні зміни під час паузи й відновлення записуються. Підтверджений випуск потребує захищеного допуску й підписаного доказу. |
| **`ec-gate`** | Публічний репозиторій. `Contents: read`, `Pull requests: read`, `Actions: read`, `Checks: read`, `Commit statuses: write`. | Читає незалежні спостереження, приймає підписані webhook `push` і PR, виставляє тільки контекст `Compass release gate` для погодженого test merge. Переходи стану передає окремому сервісу. |
| **`ec-merge`** | Публічний репозиторій. `Contents: write`, `Pull requests: read`, `Checks: read`, `Commit statuses: read`. | Єдина дозволена операція запису через сервіс — GitHub PR merge в буквальну `refs/heads/main` для записаного переходу, з очікуваним head SHA та `merge_method=merge`. |
| **`ec-publish`** | Публічний репозиторій. `Contents: write`. Bypass створення тільки тегів версій. | Для exact admission створює тег, чернетку, завантажує підписаний запис і підтверджує публікацію. Відновлення використовує той самий admission. |
| **`ec-deliver`** | Публічний репозиторій. `Contents: write`. Bypass оновлення тільки `release`. | Доставляє опублікований тег із перевіреним приймальним доказом і актуальною сумісністю. Атомарне оновлення звіряє очікуваний SHA `release`. Для ручної дії це явний `expected_release`. Автоматичний і ручний входи використовують той самий сервіс. |
| **`ec-state`** | Тільки приватний `reutenkoivan/engineering-compass-release-control`. `Contents: write`. | Атомарно додає дозволені підписані записи до `refs/heads/state` від очікуваної вершини. Публічний репозиторій поза установкою. |
| **Колектор доказів і раннер** | Колектор має тільки потрібне читання від захищених сервісів і власний ключ підпису спостережень. Ізольований раннер кандидата отримує snapshot вхідних файлів. | Незалежний колектор звіряє фактичну множину проб і результати з захищеним маніфестом. Раннер виконує проби без ключів оприлюднення, запису стану й підпису приймання. |

Реєстрації `ec-merge`, `ec-publish` й `ec-deliver` технічно мають широке
`Contents: write`. GitHub дозволяє редагувати Release з цим правом, навіть
коли тег уже існує. Тому до довіреної межі входять три захищені сервіси, які
тримають ці токени, та owner. Токени видаються лише відповідному сервісу,
короткоживучі й обмежені установкою. Ключі Apps, ключі підпису та токени
залишаються поза публічним репозиторієм і Actions. Сервіси приймають конкретні
погоджені операції з визначеними параметрами й не надають загального
GitHub API або сирих токенів. У разі відмови GitHub для PR або тега, що
зачіпає `.github/workflows`, зберегти блокування й окремо погодити
`Workflows: write` за фактичним `X-Accepted-GitHub-Permissions`. Для
`ec-deliver` склад дерева каналу не включає `.github/workflows`.
[Нативні права Release](https://docs.github.com/en/rest/releases/releases#update-a-release) ·
[GitHub PR merge](https://docs.github.com/en/rest/pulls/pulls#merge-a-pull-request)

## Захищена підстава й стан

Приватний контрольний репозиторій має дві гілки. `refs/heads/policy` зберігає
перевірений код і маніфест проб. Ідентичність активної політики прив’язана до
відповідного позапакетного переходу `main`.

| Ruleset | Ref | Умова |
| --- | --- | --- |
| `Control history` | `refs/heads/policy`, `refs/heads/state` | Заборонені видалення і non-fast-forward, bypass порожній. |
| `Control policy PR` | `refs/heads/policy` | Зміни через PR після погодження власника, bypass порожній. |
| `Control other refs` | `~ALL` з винятком `refs/heads/state` | Створення й оновлення гілок доступні лише єдиному Repository admin `reutenkoivan`. |
| `Control state writer` | `refs/heads/state` | `Restrict updates`, bypass `always` тільки для `ec-state`. Сервіс додає коміт з батьком, рівним очікуваній вершині. |

Захищений маніфест перевіряє точний вміст `.github/workflows/**`, у тому числі
тригери, виклики reusable workflows, межі токенів і джерела перевірок.
Додаткові або write-capable job у публічному репозиторії та нові шляхи до
облікових даних блокують gate. Оновлення дозволеної workflow потребує
окремо погодженої позапакетної ревізії політики. Стандартний випуск звіряє
підтверджений тег попередника в історії бази й точну рівність його `PACKAGE`
пакету бази. Пробіг для точного повернення звіряє запис вилучення й погоджене
цільове дерево. Позапакетний PR підтверджує відсутність зміни в усьому `PACKAGE`.


Потрібен план із rulesets для приватного репозиторію, для особистого облікового
запису це GitHub Pro. Перевірка тарифу й доступності є передумовою, платне
підключення потребує погодження власника.
[Доступність rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)

До merge висновок і спроба мають окремий ключ із repository ID, буквальної
цілі, PR, base/head/test-merge SHA і ревізії політики. Після readback цей
запис пов’язується з ключем фактичного push за repository ID, ціллю та
підтвердженими `before` і `after`. Записи фіксують висновок до статусу,
подію merge, докази приймання,
допуск або окремо погоджене вилучення, підтвердження повернення та ідентичність
політики. Для ще відкритого переходу зміна політики й допуск змагаються за
одну вершину Git. Володіння ключем підпису колектора дозволяє підтвердити
спостереження, а не погодити вилучення чи зміну політики. Захищений код
перевіряє дозволений вид запису й його підпис до fast-forward. Резервна копія
фіксує provenance й digest. Приймання видає підписаний запис, який видавець
прикладає до чернетки; доставник читає його та звіряє з точним кандидатом.

Сервіс merge серіалізує всі PR до `main`. Він перевіряє repository ID, ціль,
PR, base/head/test-merge SHA, очікуване Git-дерево, digest `PACKAGE`,
ідентичність політики та обидва обов’язкові результати. `Validate plugin`
повинен реально завершитися з `success` на цьому test merge. Gate перевіряє
workflow, run, job, спробу, захищений маніфест, повноту фактично виконаних
проб і незалежно зібраний доказ. `neutral`, `skipped`, результат з іншого
SHA або зелений check без відповідного доказу лишають gate відкритим.
Під час спроби `ec-gate` утримує `pending` на head SHA та інших SHA з попереднім успіхом,
`success` лишається тільки на поточному test merge. Після виклику GitHub
сервіс звіряє обох батьків, повне дерево й належність фактичного commit до
першобатьківської історії `main`. За невідомого результату цей перехід тримає
наступні merge до підтвердження. Приймання може відновити точну подію з
підписаного webhook, захищеного висновку, GitHub PR і Git. `original_run_id`
є історичним індексом, коли він існує, а допуск належить ключу переходу.
[Нативна вимога щодо status checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging) ·
[Вибір test-merge та head status у GitHub](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks#conflicts-between-head-commit-and-test-merge-commit) ·
[Узгоджені сценарії відновлення](../research/engineering-compass-structure-audit.md#фіксація-події-та-відновлення-до-допуску)

## Репетиція й перехід

1. В окремій парі тестових репозиторіїв створити ті самі rulesets та ізольовані
   тестові Apps. Підтвердити звичайний merge з contributor fork, штатну публікацію, автоматичну й ручну
   доставку, відновлення без початкового run і точне погоджене повернення.
   Записати фактичні GitHub відповіді, батьків merge, кандидати, readback refs
   і Release, ідентичності job та digest доказу.
2. Окремо спробувати прямий push від `ec-merge`, зміну цілі після перевірки,
   включно з альтернативною гілкою на тому самому SHA, старий зелений head,
   новий test merge, неповну або пропущену перевірку,
   паралельні merge і спробу оприлюднення чернетки з готовим тегом від
   недовіреного учасника. Для `ec-merge` і `ec-deliver` перевірити відмову
   інтерфейсів на сторонній запис Release. Окремо підтвердити, що та сама
   звичайна ідентичність успішно пушить у fork. Перевірити відмову старими
   обліковими даними, застарілі ревізії політики й вершини каналу, підмішаний
   доказ від іншого переходу, зупинку після створення чернетки, відкат каналу
   й відновлення стану з копії. Після retarget повернути PR до `main` та
   підтвердити нову спробу за актуальним висновком. Виконати також решту
   [погоджених приймальних проб](../research/engineering-compass-structure-audit.md#приймальні-проби).
3. У робочому репозиторії поставити пакетні злиття й випуск на паузу.
   Окремий позапакетний bootstrap PR додає read-only workflow
   `.github/workflows/validate-plugin.yml` із job `Validate plugin` та в
   цьому самому test merge забирає цю назву зі старої PR-job. Поки діють
   поточні rulesets, звірити, що саме нова job є єдиним GitHub Actions
   результатом `Validate plugin` на bootstrap PR, і тільки тоді злити його.
   Зупинити активні виконання старої публікації й доставки, вимкнути старі
   workflow за ID `429013469` і `429013472` та звірити термінальний стан
   усіх їхніх запусків. Перевірити відмову повтору для обох ID та закриття
   шляхів старих облікових даних, інвентаризувати Apps, токени й роль
   власника. Лише потім активувати нові права і звірити правила. Втрата
   підтвердження будь-якого кроку утримує перший пакетний merge відкритим.
   [Зупинка й повтор GitHub Actions](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows)
4. Перед першим merge `PACKAGE` власник отримує readback із фактичними
   `app_id`, `installation_id`, реальними правилами, відбитками ключів
   і результатом репетиції. Розбіжність прав, пропущена проба, доступ
   старого виконавця або зміна довірених ідентичностей потребує рішення
   власника перед активацією. Для фактичного push приймання перевіряє
   точний merge SHA, зібраний незалежно доказ та підтвердженого попередника.

## Предмет погодження

Погодити редакцію **R1** для ізольованої репетиції та як підставу для
підготовки робочого розгортання. У погодження входять `reutenkoivan`
як єдиний широкий людський доступ, п’ять окремих App, приватний контрольний
репозиторій, робота учасників через forks і режим лише merge commit для
`main`. Робоча активація потребує окремого підтвердження власника за
результатом репетиції та readback фактично виданих ідентифікаторів і прав. Якщо приватні rulesets недоступні, залежний
випуск лишається відкритим до вибору підтримуваного плану.
