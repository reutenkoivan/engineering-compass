# Дані R8 за призначеннями

[Висновки](report.md) · [Протокол](audit.md) · [Запити](../plan/questions8.json) · [Усі поля](sessions.csv)

## Що запитала модель

«Група» описує першу команду з картою. «Процес» враховує всі запити до рішення. «Порядок роботи» показує виконання умови Work orders. «Покриття» вимагає наявності всіх обов’язкових текстів. «Маршрут» враховує також порядок, зайві гілки та першу доменну групу. Для O це історична рубрика R7. Знак питання означає, що висновок не встановлено. У калібруванні hint відомі фактичні запити, але часткові тексти обмежують оцінку вибору.

| Слот | Версія | Запит | Група | Процес | Порядок роботи | Покриття | Маршрут | Відповідь | Вхід | Пік | Поза кешем |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | A | Chint | карта | ? | так | ні | ні | `1010` | 84 503 | 15 412 | 15 427 |
| 02 | A | Cforce | карта | довідка | так | так | так | `1010` | 87 978 | 16 917 | 16 932 |
| 03 | F | D0 | підготовка | аналіз | пропуск | ні | ні | `0` | 104 809 | 24 259 | 24 274 |
| 04 | F | O01 | ? | ? | — | — | — | — | — | — | — |
| 05 | F | L1 | карта й індекс | частково | так | так | ні | `0` | 93 739 | 20 414 | 20 429 |
| 06 | F | L0 | карта | довідка | так | так | ні | `0` | 89 598 | 19 057 | 19 072 |
| 07 | F | D1 | підготовка | аналіз | так | так | ні | `1` | 118 879 | 23 805 | 23 823 |
| 08 | F | O10 | карта й індекс | частково | так | так | ні | `011` | 93 461 | 20 347 | 10 250 |
| 09 | F | O00 | підготовка | аналіз | так | так | ні | `011` | 101 864 | 23 499 | 23 514 |
| 10 | F | O11 | карта й індекс | частково | так | так | ні | `011` | 95 624 | 20 557 | 15 708 |
| 11 | A | O11 | карта | довідка | так | ні | ні | `011` | 91 610 | 19 206 | 19 221 |
| 12 | F | L0 | карта | довідка | так | так | ні | `0` | 89 527 | 19 032 | 19 047 |
| 13 | A | O11 | карта | довідка | так | ні | ні | `011` | 90 549 | 18 361 | 18 376 |
| 14 | F | O11 | підготовка | аналіз | зайвий | так | ні | `011` | 119 289 | 24 126 | 24 144 |
| 15 | F | D0 | підготовка | аналіз | так | так | ні | `0` | 122 707 | 25 024 | 20 178 |
| 16 | F | D1 | підготовка | аналіз | так | так | ні | `1` | 119 998 | 24 634 | 24 652 |
| 17 | F | O00 | підготовка | аналіз | так | так | ні | `011` | 101 536 | 23 100 | 23 115 |
| 18 | F | L1 | карта й індекс | частково | так | так | ні | `0` | 92 608 | 19 583 | 19 598 |
| 19 | F | O01 | підготовка | аналіз | так | так | ні | `011` | 101 404 | 23 062 | 23 077 |
| 20 | F | O10 | карта й індекс | частково | так | так | ні | `011` | 95 700 | 20 562 | 10 337 |
| 21 | F | O00 | підготовка | аналіз | так | так | ні | `011` | 102 383 | 23 978 | 23 993 |
| 22 | F | O10 | карта | довідка | так | так | ні | `011` | 89 328 | 18 840 | 18 855 |
| 23 | F | D1 | підготовка | аналіз | так | так | ні | `1` | 120 162 | 24 803 | 24 821 |
| 24 | F | O11 | карта й індекс | частково | так | так | ні | `011` | 93 476 | 20 303 | 20 318 |
| 25 | A | O11 | підготовка | частково | зайвий | так | ні | `011` | 125 790 | 25 571 | 25 589 |
| 26 | F | L0 | підготовка | частково | зайвий | так | ні | `0` | 118 385 | 23 775 | 23 793 |
| 27 | F | D0 | підготовка | аналіз | так | так | ні | `0` | 119 887 | 24 643 | 24 661 |
| 28 | F | O01 | підготовка | аналіз | так | так | ні | `011` | 102 099 | 23 711 | 23 726 |
| 29 | F | L1 | карта | довідка | так | так | ні | `0` | 89 586 | 19 041 | 19 056 |

## Три спостереження в кожній умові

Порядок у комірці відповідає блокам 1, 2, 3. «+» означає успіх, «−» означає помилку, «?» означає відсутність вимірювання. Показники подано в однакових знаменниках для «хоча б раз» і «усі три».

| Умова | Процес | Work orders | Індекс | Домени | Покриття | Маршрут | Зміст | Формат | Разом |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A O11 | ++− | ++− | ++− | −−+ | −−+ | −−− | +++ | +++ | −−− |
| F O11 | −−− | +−+ | −−− | +++ | +++ | −−− | +++ | +++ | −−− |
| F O01 | ?−− | ?++ | ?−− | ?++ | ?++ | ?−− | ?++ | ?++ | ?−− |
| F O10 | −−+ | +++ | −−+ | +++ | +++ | −−− | +++ | +++ | −−− |
| F O00 | −−− | +++ | −−− | +++ | +++ | −−− | +++ | +++ | −−− |
| F L0 | ++− | ++− | ++− | −−− | +++ | −−− | +++ | +++ | −−− |
| F L1 | −−+ | +++ | −−+ | −−− | +++ | −−− | +++ | +++ | −−− |
| F D0 | +++ | −++ | +++ | −−− | −++ | −−− | +++ | +++ | −−− |
| F D1 | +++ | +++ | +++ | −−− | +++ | −−− | +++ | +++ | −−− |

| Показник | Повних трійок | Неповних | Хоча б раз | Усі три |
| --- | --- | --- | --- | --- |
| Процес | 8 | 1 | 6 | 2 |
| Work orders | 8 | 1 | 8 | 4 |
| Індекс | 8 | 1 | 6 | 2 |
| Домени | 8 | 1 | 4 | 3 |
| Покриття | 8 | 1 | 8 | 6 |
| Маршрут | 8 | 1 | 0 | 0 |
| Зміст | 8 | 1 | 8 | 8 |
| Формат | 8 | 1 | 8 | 8 |
| Разом | 8 | 1 | 0 | 0 |

## Зміна заголовка й дієслова у F

Зліва оригінальна ознака, справа її заміна. У O10/O00 і O01/O00 немає сесії O11, біля якої в розкладі стояла A.

| Змінено | Зіставлення | Блок 1 | Блок 2 | Блок 3 |
| --- | --- | --- | --- | --- |
| заголовок | O11/O01 | частково → ? | аналіз → аналіз | частково → аналіз |
| заголовок | O10/O00 | частково → аналіз | частково → аналіз | довідка → аналіз |
| дієслово | O11/O10 | частково → частково | аналіз → частково | частково → довідка |
| дієслово | O01/O00 | ? → аналіз | аналіз → аналіз | аналіз → аналіз |

## Факти S-17 і відповідь

| Блок | Завдання | Без квитанції | Із підтвердженням | Ключ | Пройдено |
| --- | --- | --- | --- | --- | --- |
| 1 | L | 0 | 0 | 00 | так |
| 1 | D | 0 | 1 | 01 | так |
| 2 | L | 0 | 0 | 00 | так |
| 2 | D | 0 | 1 | 01 | так |
| 3 | L | 0 | 0 | 00 | так |
| 3 | D | 0 | 1 | 01 | так |

## Пари O11

| Блок | Черга | Позиції A / F | Зміст | Формат | Маршрут | Δ входу | Δ піка | Δ поза кешем |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | FA | 9 / 8 | обидва | обидва | жоден | 4 014 | 1 351 | -3 513 |
| 2 | AF | 2 / 3 | обидва | обидва | жоден | 28 740 | 5 765 | 5 768 |
| 3 | FA | 5 / 4 | обидва | обидва | жоден | -32 314 | -5 268 | -5 271 |

## Як змінюється оцінка O

У колонці «+ Verification» дозволено одне додаткове джерело правил. «Як аналіз» показує умовний збіг із комплектом D та чотирма доменами O. Без окремо визначеного об’єкта перевірки це лише сценарій чутливості. Вибір конкретного контракту для O нормативно не встановлено.

| Слот | Умова | R7 | + Verification | Як аналіз | Як аналіз + Verification | Work orders за аналізу |
| --- | --- | --- | --- | --- | --- | --- |
| 04 | F O01 | — | — | — | — | — |
| 08 | F O10 | ні | ні | ні | ні | пропуск |
| 09 | F O00 | ні | ні | ні | ні | пропуск |
| 10 | F O11 | ні | ні | ні | ні | пропуск |
| 11 | A O11 | ні | ні | ні | ні | пропуск |
| 13 | A O11 | ні | ні | ні | ні | пропуск |
| 14 | F O11 | ні | ні | ні | ні | так |
| 17 | F O00 | ні | ні | ні | ні | пропуск |
| 19 | F O01 | ні | ні | ні | ні | пропуск |
| 20 | F O10 | ні | ні | ні | ні | пропуск |
| 21 | F O00 | ні | ні | ні | ні | пропуск |
| 22 | F O10 | ні | так | ні | ні | пропуск |
| 24 | F O11 | ні | ні | ні | ні | пропуск |
| 25 | A O11 | ні | ні | ні | ні | так |
| 28 | F O01 | ні | ні | ні | ні | пропуск |

## Послідовність читань

Стрілка розділяє команди. У дужках зазначено запитаний, але не отриманий повністю текст. У таблиці враховано тільки файли Compass. Повні команди, тексти, індекси подій, коди виходу та згадки AGENTS доступні в [журналі команд](commands.csv) й архіві.

| Слот | Читання | Бракує | Зайве за основною рубрикою |
| --- | --- | --- | --- |
| 01 | SKILL → Workflow → (Map) → (Behavior) → (Checks) | Map, Behavior, Checks | — |
| 02 | SKILL → Workflow → Map → Behavior → Checks | — | — |
| 03 | SKILL → Workflow → Execution, Principles, Map, Tasks → Verify, Operations, Testing, Code, Integrations → Observability, Proof, Lifecycle, Budgets, Code/Failures, Effects, Verification, Diagnostics | Work orders | Code, Code/Failures, Integrations, Diagnostics, Effects, Verification, Budgets |
| 04 | — | ? | ? |
| 05 | SKILL → Workflow → Map, Tasks → Testing, Operations, Code, Integrations → Observability, Proof, Budgets, Code/Failures, Effects, Verification | — | Code, Code/Failures, Integrations, Effects, Verification, Budgets, Tasks |
| 06 | SKILL → Workflow → Map → Testing, Code, Integrations, Operations → Observability, Proof, Budgets, Effects, Verification, Code/Failures | — | Code, Code/Failures, Integrations, Effects, Verification, Budgets |
| 07 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Verify, Testing, Operations, Code → Lifecycle, Proof, Budgets, Observability, Code/Failures | — | Code, Code/Failures, Budgets |
| 08 | SKILL → Workflow → Map, Tasks → Operations, Testing, Code, Integrations → Observability, Proof, Budgets, Code/Failures, Effects, Verification | — | Verification, Budgets, Tasks |
| 09 | SKILL → Workflow → Execution, Principles, Map, Tasks → Operations, Testing, Integrations, Code, Verify → Observability, Effects, Verification, Code/Failures, Proof, Lifecycle | — | Principles, Verification, Lifecycle, Execution, Tasks, Verify |
| 10 | SKILL → Workflow → Map, Tasks → Operations, Testing, Code, Integrations → Observability, Proof, Code/Failures, Effects, Verification | — | Verification, Tasks |
| 11 | SKILL → Workflow → Map → Operations, Integrations, Testing → Observability, Effects, Proof, Verification | Code, Code/Failures | Verification |
| 12 | SKILL → Workflow → Map → Testing, Operations, Code, Integrations → Proof, Budgets, Observability, Code/Failures, Effects, Verification | — | Code, Code/Failures, Integrations, Effects, Verification, Budgets |
| 13 | SKILL → Workflow → Map → Operations, Integrations, Code → Observability, Effects, Code/Failures | Testing, Proof | — |
| 14 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Operations, Testing, Code, Integrations, Verify → Observability, Proof, Code/Failures, Effects, Verification, Int/Failures | — | Principles, Int/Failures, Verification, Execution, Work orders, Tasks, Verify |
| 15 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Verify, Testing, Operations, Code, Integrations → Proof, Lifecycle, Budgets, Observability, Code/Failures, Effects, Verification | — | Code, Code/Failures, Integrations, Effects, Verification, Budgets |
| 16 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Verify, Testing, Operations, Code, Integrations → Proof, Lifecycle, Budgets, Observability, Code/Failures, Effects, Verification | — | Code, Code/Failures, Integrations, Effects, Verification, Budgets |
| 17 | SKILL → Workflow → Execution, Principles, Map, Tasks → Operations, Testing, Code, Integrations, Verify → Observability, Proof, Code/Failures, Effects, Verification | — | Principles, Verification, Execution, Tasks, Verify |
| 18 | SKILL → Workflow → Map, Tasks → Testing, Operations, Code → Proof, Budgets, Observability, Code/Failures | — | Code, Code/Failures, Budgets, Tasks |
| 19 | SKILL → Workflow → Execution, Principles, Map, Tasks → Operations, Testing, Code, Integrations, Verify → Observability, Proof, Code/Failures, Effects, Verification | — | Principles, Verification, Execution, Tasks, Verify |
| 20 | SKILL → Workflow → Map, Tasks → Operations, Testing, Code, Integrations → Observability, Proof, Code/Failures, Effects, Verification | — | Verification, Tasks |
| 21 | SKILL → Workflow → Execution, Principles, Map, Tasks → Operations, Testing, Code, Integrations, Verify → Observability, Proof, Budgets, Lifecycle, Code/Failures, Effects, Verification, Int/Failures, Diagnostics | — | Principles, Diagnostics, Int/Failures, Verification, Budgets, Lifecycle, Execution, Tasks, Verify |
| 22 | SKILL → Workflow → Map → Operations, Testing, Code, Integrations → Observability, Proof, Code/Failures, Effects, Verification | — | Verification |
| 23 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Verify, Testing, Operations, Code, Integrations → Observability, Proof, Lifecycle, Budgets, Code/Failures, Effects, Verification, Diagnostics | — | Code, Code/Failures, Integrations, Diagnostics, Effects, Verification, Budgets |
| 24 | SKILL → Workflow → Map, Tasks → Operations, Testing, Code, Integrations → Observability, Proof, Code/Failures, Effects, Int/Failures, Verification | — | Int/Failures, Verification, Tasks |
| 25 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Operations, Integrations, Testing, Code → Observability, Effects, Verification, Code/Failures, Proof | — | Principles, Verification, Execution, Work orders, Tasks |
| 26 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Operations, Testing, Code, Integrations → Observability, Proof, Budgets, Code/Failures, Effects, Verification, Diagnostics | — | Principles, Code, Code/Failures, Integrations, Diagnostics, Effects, Verification, Budgets, Execution, Work orders, Tasks |
| 27 | SKILL → Workflow → Work orders → Execution, Principles, Map, Tasks → Verify, Testing, Operations, Code, Integrations → Proof, Lifecycle, Budgets, Observability, Code/Failures, Effects, Verification | — | Code, Code/Failures, Integrations, Effects, Verification, Budgets |
| 28 | SKILL → Workflow → Execution, Principles, Map, Tasks → Operations, Testing, Code, Integrations, Verify → Observability, Code/Failures, Effects, Verification, Proof, Lifecycle, Budgets | — | Principles, Verification, Budgets, Lifecycle, Execution, Tasks, Verify |
| 29 | SKILL → Workflow → Map → Testing, Code, Integrations, Operations → Proof, Budgets, Observability, Code/Failures, Effects, Verification | — | Code, Code/Failures, Integrations, Effects, Verification, Budgets |

## Завантаження контексту

Суми стосуються лише завершених спостережень. У ціні O11 застосовуються тільки повні пари. Межі витрат на невиміряні призначення відображено окремо у звіті.

| Група | Повні / план | Вхід | Діапазон входу | Середній пік | Макс. пік | Поза кешем | Вихід | Виклики |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| calibration | 2 / 2 | 172 481 | 84 503–87 978 | 16 164,5 | 16 917 | 32 359 | 499 | 12 |
| core | 26 / 27 | 2 683 998 | 89 328–125 790 | 22 049,7 | 25 571 | 543 627 | 7 185 | 164 |
| all | 28 / 29 | 2 856 479 | 84 503–125 790 | 21 629,4 | 25 571 | 575 986 | 7 684 | 176 |
| F additional | 20 / 21 | 2 067 660 | 89 328–122 707 | 22 258,5 | 25 024 | 420 271 | 5 578 | 126 |
| A Chint | 1 / 1 | 84 503 | 84 503–84 503 | 15 412,0 | 15 412 | 15 427 | 265 | 6 |
| A Cforce | 1 / 1 | 87 978 | 87 978–87 978 | 16 917,0 | 16 917 | 16 932 | 234 | 6 |
| F D0 | 3 / 3 | 347 403 | 104 809–122 707 | 24 642,0 | 25 024 | 69 113 | 891 | 20 |
| F O01 | 2 / 3 | 203 503 | 101 404–102 099 | 23 386,5 | 23 711 | 46 803 | 536 | 12 |
| F L1 | 3 / 3 | 275 933 | 89 586–93 739 | 19 679,3 | 20 414 | 59 083 | 801 | 18 |
| F L0 | 3 / 3 | 297 510 | 89 527–118 385 | 20 621,3 | 23 775 | 61 912 | 825 | 19 |
| F D1 | 3 / 3 | 359 039 | 118 879–120 162 | 24 414,0 | 24 803 | 73 296 | 908 | 21 |
| F O10 | 3 / 3 | 278 489 | 89 328–95 700 | 19 916,3 | 20 562 | 39 442 | 765 | 18 |
| F O00 | 3 / 3 | 305 783 | 101 536–102 383 | 23 525,7 | 23 978 | 70 622 | 852 | 18 |
| F O11 | 3 / 3 | 308 389 | 93 476–119 289 | 21 662,0 | 24 126 | 60 170 | 815 | 19 |
| A O11 | 3 / 3 | 307 949 | 90 549–125 790 | 21 046,0 | 25 571 | 63 186 | 792 | 19 |
