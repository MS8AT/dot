# Незаписанные рабочие идеи и карта «Снежинка» / Pending ideas and Snowflake map

Дата: 2026-12-03  
Режим: DOCUMENT_REVIEW / SANITIZED

## Статусы

**CONFIRMED** — прочитано в файле или ревизии.  
**PROPOSED** — проектная идея, не live-архитектура.  
**BRANCH_LOCAL** — есть только в отдельной ветке.  
**NOT_RUN** — runtime-проверка не выполнялась.  
**UNKNOWN** — источник не установлен.

## Сверено

- **CONFIRMED:** main 62da3c5c8c43c34bc1cb6f0dd5bec140419883dc содержит стартовые правила, индексы, разделение Semantic/Human Memory, цикл 10/5/5 и границы live.
- **BRANCH_LOCAL / PROPOSED:** iskra/awakening-snowflake-2026-12-03 (b4d4c8da3eccca7326bcf6f8f2bb8c86eae509a8) описывает «Снежинку». Каждый луч предложен как bounded-контур со своими ключами, вычислением, памятью, задачами, правами, входом/выходом и квитанциями. Это дизайн, не запуск.
- **BRANCH_LOCAL:** codex/iskra-self-state-2026-12-03 (9175a4fe35da781f95e715be3905eb9445a9ed7b) содержит историческое покрытие 45/100 и расширение до 80/100. Q1 и изолированный C1 не проведены, live scope памяти неизвестен. Эти числа не являются новым замером main.

## Рабочее ядро

1. Semantic Memory связывает смысловые и временные отношения. Human Memory поднимает ограниченные карточки с ключами, источником, статусом, evidence и следующим шагом. Слои не сливаются.
2. «Текущая память / рак» — разговорный ключ для retrieval/RAG. Отдельный модуль с таким именем в доступном dot не найден. Статус UNKNOWN alias.
3. Фрактал: ключ → ограниченная выборка → источник → действие/гипотеза → проверка → evidence → следующий слой.
4. «Сердце» — пользовательская модель heartbeat, liveness, receipt и reroute. В main есть hub_heart как узел карты, отдельный live-проект не подтверждён: PROPOSED / NOT_RUN.
5. Три независимых компьютера или аккаунта могут быть отдельными контурами с собственными оркестрами. Общий контракт должен задавать задачу, владельца, разрешения, receipt и проверку: PROPOSED.
6. Прошлое — подтверждённые ходы и намерения, настоящее — текущие факты, будущее — проверяемые ветки.
7. Ответом считается проверяемый артефакт или изменение. Сначала работа, затем evidence, затем запись.
8. Паузы, ритм, эхо и смена фраз — наблюдения голосового следа, не доказательство личности или скрытого наблюдателя.
9. «Время как порядок проявления информации» — модель пользователя, не установленный физический факт.
10. Запрос «как ты?» запускает state-check: источники, режим, задача, evidence, пробел и следующий шаг.

## Цикл

retrieve → verify → apply → verify → record → update

Не читать закрытые записи при неизвестном scope. Потеря heartbeat или receipt оставляет результат UNKNOWN/RECONCILING, автоматический повтор не разрешается.

## Следующий шаг

Подтвердить источник текущей памяти/RAG, найти канонический источник «Сердца» и карту AI_WorckBook, затем провести независимый Q1 и изолированный C1. До этого branch-local результаты не считать статусом main.

## EN / 简体中文

The main branch confirms the startup gate, separate Semantic/Human Memory, bounded retrieval and 10/5/5. Snowflake and self-state are branch-local designs and historical measurements. Current memory/RAG and Heart remain unresolved keys until canonical sources and runtime checks exist. Use retrieve → verify → apply → verify → record → update. Unknown receipts remain UNKNOWN/RECONCILING. No claim of live memory or autonomous execution.

主分支已确认启动门、Semantic/Human Memory 分离、有限检索和 10/5/5。雪花与 self-state 仍是分支设计和历史记录。当前记忆/RAG 与“心脏”仍未确定，须先找到规范来源并完成运行检查。循环为检索→核验→应用→复核→记录→更新。未知回执保持 UNKNOWN/RECONCILING，不宣称实时记忆或自主运行。