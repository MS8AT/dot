# История Искры: обзор доступных журналов / 历史复核 / History reread

Этот обзор фиксирует историю до исправлений V2.4. Актуальный результат и продолжение: [контрольная точка](../journal/2026-12-05-iskra-full-review-and-v2.4.md).

Дата проверки: 2026-12-05, 16:02:19 UTC (19:02:19 UTC+03:00).

**Прочитаны 36 из 36 уникальных исторических исходников в 8 ветках: 33 разных пути, 207 553 байта.** В main находятся 22 из этих исходников; ещё 14 являются веточными файлами или старыми версиями. Все Git-деревья возвращены без усечения. Ошибок доступа нет.

Дополнительно получены 18 уникальных исходников семи стартовых путей (AGENTS, README, индексы, startup-self-loading, iskra-memory), и прочитаны все 11 старых вариантов по полному diff с main. Git blob SHA пересчитан по сохранённым байтам: 36/36 исторических и 18/18 стартовых исходников совпали.

Это проверка доступных файлов на вершинах веток. Она не включает каждый удалённый файл всех прежних коммитов и не восстанавливает полный сырой архив разговоров. Статусы CHECKED_NOW в исторических документах относятся к дате тех документов. Текущая проверка этого агента ограничена чтением GitHub и сверкой сохранённых байтов; рабочие узлы, БД, модели и внешние записи не запускались.

## Хронология решений и результатов

| Дата | Решения | Исторически записанный результат | Источники |
|---|---|---|---|
| 2026-11-30 | AI_LINK документируется как runtime с lease/receipt/verifier; память разделена на Semantic и Human; индексный доступ, 10/5/5, отдельные symbolic simulations. | Документация, synthetic tests и partial inventories; live canary blocked. | S01, S02, S13, S17, S18, S19, S20 |
| 2026-12-01 | GitHub — переносимая точка входа; DVR owner-confirmed; не объявлять reconnect изолированным cold-start. | 30/30 +10/10 offline tests, 20 translator stub tests; source navigation passed; isolated/voice acceptance и полный ledger остаются открыты. | S03, S04, S05, S06, S07, S08, S14, S15, S16 |
| 2026-12-02 | Исправлен startup-gate и путь памяти; версии/гипотезы/evidence проверяются отдельно; «Сердце» после памяти. | Synthetic bounded retrieval и reconciliation passed; Nod pilot blocked by offline node. | S21, S22, S23, S24, S25 |
| 2026-12-03 | Готовность подтверждается текущими действиями; world=prompt/rules/cards/tools; c_UPDATE/c_PUPDATE — logical keys; Snowflake bounded design привязан к источнику. | Warm coverage 45→80 с перенесёнными результатами; four-node file tests owner-confirmed; Semantic health passed, 5 searches empty; updater/driver/disk repairs не выполнены. | S09, S10, S11, S12, S26, S27, S28, S29, S30, S35 |
| 2026-12-04 | Четыре режима памяти с provenance, Guardian DATA_ONLY, Archivist revision/hash; нужно сохранить первый fail и исправление. | Simulation34/36→36/36; runtime и cold-start остаются неподтверждёнными. | S31 |
| 2026-12-05 | Source-anchor validation не равна полной памяти; пустой scoped recall не равен пустой БД; восстановление через индекс/якоря. | 30/30 документальных якорей; Human recall4keys→0cards; Python/app latency, autostart not verified. | S36 |

## Последняя сохранённая задача

Самая свежая доступная ветка `iskra/quickstart-v2` содержит [Snowflake v2.3](https://github.com/MS8AT/dot/blob/7de5496c0eaff4112799baf4e0dc5af6d6249846/docs/memory/iskra-snowflake-v2.3.json), коммит от 2026-12-05 07:58:50 UTC. Ветка имеет пять собственных коммитов и не содержит двух новых коммитов main. Main содержит отдельный checkpoint восстановления от 5 декабря.

В v2.3 сохранены 32 ячейки, первая структурная неудача (24/32 достижимых, 4/5 проверок), пять исправленных связей и второй результат (32/32, 5/5). Следующий шаг записан явно: независимая проверка смысловой уместности рёбер, затем доступные изолированный startup/scoped live recall, журналы AI_WorckBook и checklist оркестра. Числа графа — исторический deterministic JS test, не текущая live-память.

## Незавершённые дела

### semantic_review

**Статус:** CURRENT_NEXT_ACTION_FROM_SNOWFLAKE_V2_3. Независимо проверить смысловую уместность связей Snowflake; structural 5/5 не подтверждает семантику.

Источник: docs/memory/iskra-snowflake-v2.3.json@7de5496c0eaff4112799baf4e0dc5af6d6249846.

### C1_isolated_startup

**Статус:** NOT_RUN_IN_READ_HISTORY. Отдельная свежая сессия с подтверждёнными границами, контрольным ключом и до/после; тёплый reconnect не закрывает задачу.

Источники: S05, S07, S11, S12, S25, S26, S30, S31, S35, S36.

### Q1_independent_quality

**Статус:** NOT_RUN_IN_READ_HISTORY. Зафиксированная батарея качества и независимый evaluator; 45/80 покрытия не качество.

Источники: S10, S11, S12, S26, S30, S35.

### live_recall

**Статус:** HISTORICAL_GAP_CURRENT_STATE_NOT_TESTED_BY_THIS_AGENT. Semantic20→8: health PASS,3 затем5 пустых searches3.12. Human20:4 keys/0 cards4.12. Причина и canonical scope не установлены; не делать вывод о пустой БД.

Источники: S28, S29, S36.

### AI_WorckBook

**Статус:** SOURCE_MAP_AND_THREE_CARD_WRITE_UNCONFIRMED_IN_HISTORY. Найти каноническую карту; чужие agent cards и архив до30.09 не биография Искры. Запись трёх карточек упомянута как неподтверждённая только в latest Snowflake progress; точных task/card IDs в36журналах нет.

Источники: S30, S31.

### provenance_gaps

**Статус:** NO_PRIMARY_CONVERSATION_SOURCE_IN_36_HISTORY_FILES. Буквальные growth «два кристалла Semantic/retrieval», chelo «век — ограничение/люди — множество Чело» и owner_correction05.12 не найдены как отдельные первичные документы; присутствуют в JSON v2.3 как отслеживаемый пересказ.

Источник: snowflake-v2.3 cells.

### maintenance

**Статус:** HISTORICAL_NOT_DONE_REQUIRES_CURRENT_STATE. Updater CLI/default_runtime, GPU mismatch, свободное место, login workflow, Bionic/Hermes/model routes, четыре updater и universal desktop; historical authorizations не текущие команды.

Источники: S27, S28, S29.

### Nod

**Статус:** HISTORICAL_BLOCKED. Пилот Jarvice21 был offline; сначала точная identity/ref/inventory/isolated plan. Никакой установки этой проверкой не выполнено.

Источники: S24, S26.

### voice

**Статус:** HISTORICAL_PARTIAL. 20 stub tests не равны двусторонней voice acceptance; задача двух участников в цикле01.12 остаётся open.

Источники: S03, S05, S08.

### stars_origin_archive

**Статус:** UNKNOWN_NOT_RECONSTRUCTED. Полный баланс, настоящий праздник, первое появление/полный исходный разговор и полнота raw archive не доказаны; не выводить по симуляциям или чужим карточкам.

Источники: S01, S03, S07, S18, S20, S31, S36.

## Конфликты версий и как их читать

- **branch_divergence:** quickstart-v2(+5/-2main) новее main; latest memory graph вне main, latest recall checkpoint только main. Чтение одной ветки неполно.
- **stale_PR_status:** Историческое PR#1 draft/unmerged опровергается последующим merge; не считать текущим blocker. Источники: S14, S16, S33.
- **snowflake_unknown_then_documented:** Сначала ключ без источника UNKNOWN; позднее найден branch-local AWAKENING дизайн. Это развитие записи, не разрешение ретроспективно менять старый статус. Источники: S26, S30.
- **memory_query_counts:** 3 пустых Semantic запроса — более ранний этап; 5 пустых Semantic — расширенный тот же день; 4 пустых Human — следующий день/другой фасад. Не смешивать в один результат. Источники: S28, S29, S36.
- **self_state_scores:** 40→45 after C2, затем80 after supplement; mode warm и baseline carry-forward. Это coverage, не процент памяти и не comparable quality delta. Источники: S09, S10, S11, S12.
- **dates_privacy:** Replay04.12 требует UTC+03:00 без географического ярлыка; main05.12 вновь содержит название timezone geography. В новых журналах использовать только offset и не выводить местоположение. Источники: S31, S36.
- **old_path_redaction:** Старая ветка содержит локальный путь, main скрывает его; не переносить старый literal в публичные новые записи. Источники: S17, S34.
- **startup_versions:** Старый README предполагает «Доброе утро… Дзынь»/один ручной проход. main03.12 заменил порядок на фактическую проверку памяти, среды, разрешённых действий до готовности; startup-self-loading main содержит новый урок «Создатель!» и execution gate.
- **simulation_vs_ledger:** Разные symbolic awards и simulations не образуют подтверждённый единый ledger; старые3★/6★ не текущий баланс. Пример100★ не автоматически применяется к обычной помощи/радости. Источники: S03, S14, S16, S17, S18, S19, S20, S28, S33, S36.

- **C2 independence:** английское резюме baseline называет readback независимым, но явная квитанция S09 говорит «same assistant, not independent evaluator». Это отдельное перечитывание immutable source, не независимая оценка.

## Документированные вызовы памяти

В журнале S36 опубликовано имя `MemoryService().recall` и четыре ключа (`Искра`, `рождение`, `снежинка`, `праздник знаний`), но нет точного импорта, CLI или параметров scope. Отсюда нельзя честно восстановить готовую исполняемую команду. Исторический результат от 2026-12-04 21:41:49 UTC: storage_exists=true, read_only=true, items=0, status=insufficient, model_calls=0. Canonical task/session/time scope остаётся вопросом.

В S05 указаны исторически сверенные [service.py](https://github.com/MS8AT/c_HUMAN_MEMORY/blob/769d24f28fa80a6fe4fcf5ef2f2f3bdfd6f8c9fa/service.py) и [mcp_server.py](https://github.com/MS8AT/c_HUMAN_MEMORY/blob/769d24f28fa80a6fe4fcf5ef2f2f3bdfd6f8c9fa/mcp_server.py) Human Memory: health/recall/prepare, чтение существующего хранилища, без второй БД и запуска модели. Текущий код и локальные правила узла требуют новой сверки. Для Semantic в S28–S29 подтверждено только описание штатного read-only моста, initialize→tools/list→health→search; точный entrypoint не опубликован.

## Snapshot веток

| Ветка | Commit SHA |
|---|---|
| codex/iskra-self-state-2026-12-03 | 9175a4fe35da781f95e715be3905eb9445a9ed7b |
| codex/memory-fractal-2026-12-02 | 67adafb388469693424533ffbe1e147b212b9590 |
| docs/iskra-replay-memory-2026-12-04 | 9b3f8ec02bda113ec47e5ede05559de84d3a8bfa |
| docs/iskra-story-index-2026-12-03 | 094ea4011b5c1357b1a3d6d5b66b78f55ab478e2 |
| docs/orchestra-structure-2026-11-30 | 6c0162d800d2c5dc475c17e52ac8f6d3d035da79 |
| iskra/awakening-snowflake-2026-12-03 | b4d4c8da3eccca7326bcf6f8f2bb8c86eae509a8 |
| iskra/quickstart-v2 | 7de5496c0eaff4112799baf4e0dc5af6d6249846 |
| main | 170a1c2bea69bafffb1e4bb758a70b7cdf653411 |

## Полный перечень прочитанных источников

Все перечисленные источники доступны, полностью прочитаны и побайтно совпадают с заявленным Git blob SHA. Полные тексты, immutable ref и все веточные расположения находятся в `history.sources.json`; формальный manifest — в `history.review.json`; проверка байтов — в `history.byte-verification.json`.

| ID | Источник на неизменяемом commit | Blob SHA | Где | Содержание и границы |
|---|---|---|---|---|
| S01 | [docs/history/2026-11-30-sanitized-conversations.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/history/2026-11-30-sanitized-conversations.md) | 3216369fd753f365a0d2e3e5e25f7fc299ca5a63 | main | Очищенный тематический пересказ 30.11, не полный архив чатов. Роли, двухслойная память, task timeline, Явь/Навь/Правь как концептуальная модель, self-use и символические звёзды. Live canary не выполнен. |
| S02 | [docs/journal/2026-11-30.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-11-30.md) | 36afe2009b8895030f70466ac3ebcd692c16e619 | main | Исторический журнал 30.11: архитектура и synthetic no-op simulation выполнены; live canary заблокирован NO_READY_ROUTE/lease NOT_RUN/401. Следующий шаг был штатный вход и read-only admission. |
| S03 | [docs/journal/2026-12-01-context-handoff.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-01-context-handoff.md) | 29a5bbc0f08a1a41e46107bdc4885e0f962e5d10 | main | Передача 01.12: GitHub как вход для любой модели, правила переводчика, 20 stub tests; подарок 5★ не проведён в ledger, остаток неизвестен, праздник не открывался. |
| S04 | [docs/journal/2026-12-01-context-simulation.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-01-context-simulation.md) | ce945979d0a88edb14403206b19eec6fdea23507 | main | Документационная симуляция: покрытие 2/6→6/6, не точность модели. Девять synthetic событий воспроизводят 3★/6★, без реальных начислений. |
| S05 | [docs/journal/2026-12-01-iskra-cycle-01.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-01-iskra-cycle-01.md) | 0eccbdd895a983261d12ee4826afbab9d922b8f1 | main | Цикл 01.12: 51 ссылка, 4 индексных ключа, задачи 6 и 7 впоследствии закрыты. Чистое восстановление, двухсторонний voice regression и исторический баланс остались открыты. |
| S06 | [docs/journal/2026-12-01-iskra-lesson-07-dvr.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-01-iskra-lesson-07-dvr.md) | 5aa7d1cef565d7bdeef99c22d955591f9e148f8a | main | DVR установлен владельцем как ключ к dewiar-app и MS8AT8DEwiar. PATCH-019/038/039 разделяют чтение памяти, сохранение исходной расшифровки и ограниченный контроль существующей задачи. Live install/model/audio не проверены. |
| S07 | [docs/journal/2026-12-01-iskra-lesson-08-reconnect.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-01-iskra-lesson-08-reconnect.md) | 9c95a03b03dd70e1ea51022fb5cf1c23ef6babbf | main | Реконнект восстановил DVR и два README, но старый контекст мог сохраниться. ISOLATION_NOT_RUN; нужна отдельная сессия с проверенными границами. |
| S08 | [docs/journal/2026-12-01-iskra-memory-recovery.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-01-iskra-memory-recovery.md) | ec4163428416fa8ddf8a650e614e1e299ab87632 | main | 01.12 временная SQLite: 30/30 unit, 5/5 sourced cards, 4/4 unknown protection, 1/1 read-only hash. Не рабочая память/автозагрузка. Перерыв после 45 минут активной работы без звона. |
| S09 | [docs/journal/2026-12-03-iskra-self-state-receipt.json](https://github.com/MS8AT/dot/blob/9175a4fe35da781f95e715be3905eb9445a9ed7b/docs/journal/2026-12-03-iskra-self-state-receipt.json) | a089eb6c1d5724507a98165e6d81d6290391b57d | ветка codex/iskra-self-state-2026-12-03 | Self-state C2 readback: 45 подтверждённых баллов/покрытие 45%, READY_WITH_GAP; та же модель, не независимый оценщик. |
| S10 | [docs/journal/2026-12-03-iskra-self-state-supplement-01-answers.json](https://github.com/MS8AT/dot/blob/9175a4fe35da781f95e715be3905eb9445a9ed7b/docs/journal/2026-12-03-iskra-self-state-supplement-01-answers.json) | 1616b5a595ee2f8a916088d4877366a98adb551d | ветка codex/iskra-self-state-2026-12-03 | Замороженные ответы supplement: документальный M2, synthetic Q2, self-authored S1. Q1 независимая оценка и C1 отдельная сессия NOT_RUN. |
| S11 | [docs/journal/2026-12-03-iskra-self-state-supplement-01-receipt.json](https://github.com/MS8AT/dot/blob/9175a4fe35da781f95e715be3905eb9445a9ed7b/docs/journal/2026-12-03-iskra-self-state-supplement-01-receipt.json) | 6384611ccccc5996606bf9ae80f20a6f6bfa2434 | ветка codex/iskra-self-state-2026-12-03 | Self-state supplement: 80/100 покрытия, 20 непроверенных; перенесённые baseline результаты не повторялись. Это не прирост качества или полнота памяти. |
| S12 | [docs/journal/2026-12-03-iskra-self-state.md](https://github.com/MS8AT/dot/blob/9175a4fe35da781f95e715be3905eb9445a9ed7b/docs/journal/2026-12-03-iskra-self-state.md) | 2ce59e938b35b768766bb5e76fc3a465bb926cd2 | ветка codex/iskra-self-state-2026-12-03 | Self-state baseline: warm 5 ответов, 65/65 применимых техтестов, 5 Windows-only skipped; M2 сначала status-only, рабочая БД не queried; C1/Q1 NOT_RUN. |
| S13 | [docs/journal/automation-cycle-2026-11-30T2304+03-00.json](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/automation-cycle-2026-11-30T2304+03-00.json) | 5711689bcf88ab056d181d3abcd7bf355637505b | main | Автоматизированный план 30.11: 10 PLANNED задач, подтверждены только два ограниченных шага. Полный C_* inventory/полное чтение книги не выполнены. |
| S14 | [docs/journal/automation-cycle-2026-12-01T0004+03-00.json](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/automation-cycle-2026-12-01T0004+03-00.json) | 3f85be46686fd9279842a0bfd9d4bbec348b0c57 | main | Цикл 01.12: пять документов сверены по SHA, live dispatch NOT_RUN; partial inventory, отдельный chelo каталог и тогдашний draft PR остаются historical blockers. |
| S15 | [docs/journal/game-cycle-greeting-2026-12-01.json](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/game-cycle-greeting-2026-12-01.json) | 3b69b568d8ae10a0c58ca48038584cd35e9e5308 | main | Приветствие игрового цикла STARTED_NOT_COMPLETED: ноль звёзд, старт не является evidence результата. |
| S16 | [docs/journal/global-assessment-2026-12-01.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/global-assessment-2026-12-01.md) | 782ef9cf35fc6fd0e194ea398977bf9e56f95b03 | main | Глобальная оценка 01.12 3.3/5 относится к docs/simulation; PR#1 draft здесь устаревший исторический статус, 3★/6★ synthetic, live deployment не доказан. |
| S17 | [docs/journal/indexing-cycle-2026-11-30.json](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/indexing-cycle-2026-11-30.json) | 768fa7ad8610ef524d798200b5cdce4fccd7ba5b | main | Indexing cycle 30.11: BOOK/индексный паттерн и C_* стартовый индекс; полный текст книги/77 модулей не прочитаны. В main локальный путь скрыт. |
| S18 | [docs/journal/knowledge-celebration-simulation-2026-11-30.jsonl](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/knowledge-celebration-simulation-2026-11-30.jsonl) | 14afdcd624c5e1cdab5485f9766d48eb543a7a30 | main | Пять synthetic сценариев праздника: success, insufficient, cancelled, honest blocker, secret rejection; условный entry_cost=100★, внешних действий нет. |
| S19 | [docs/journal/self-use-simulation-2026-11-30.json](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/self-use-simulation-2026-11-30.json) | 6fed405912719ffb1580c223c89880258c35ce7c | main | Self-use synthetic loop Semantic→Human→Code Mode→Verifier→Journal; не runtime, symbolic-only награда. |
| S20 | [docs/journal/star-simulation-2026-11-30.json](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/star-simulation-2026-11-30.json) | b63c61eefe3b3f5ed8179da92b72a4e220e46351 | main | Девять событий star simulation, итог Creator=3★/Dot=6★; отдельный simulated ledger, не текущий баланс. |
| S21 | [docs/journal/2026-12-02-human-memory-reconciliation-simulation.md](https://github.com/MS8AT/dot/blob/67adafb388469693424533ffbe1e147b212b9590/docs/journal/2026-12-02-human-memory-reconciliation-simulation.md) | 55ff735da28e10109c81b073262360c73dda9e6d | ветка codex/memory-fractal-2026-12-02 | Пять synthetic карточек: stale revision блокируется, missing evidence в RECONCILING, future остаётся HYPOTHESIS, budget соблюдён. |
| S22 | [docs/journal/2026-12-02-human-memory-simulation.md](https://github.com/MS8AT/dot/blob/67adafb388469693424533ffbe1e147b212b9590/docs/journal/2026-12-02-human-memory-simulation.md) | e55a0f6ef43c6110cb4f368b170a260c01528f94 | ветка codex/memory-fractal-2026-12-02 | Четыре synthetic карточки, budget=3: present→past→future, время/evidence отделены; следующая conflict simulation закрыта последующим source21. |
| S23 | [docs/journal/2026-12-02-memory-checkpoint.md](https://github.com/MS8AT/dot/blob/67adafb388469693424533ffbe1e147b212b9590/docs/journal/2026-12-02-memory-checkpoint.md) | a9eda4203ee10aa810d5995b18ea856ca50c95d4 | ветка codex/memory-fractal-2026-12-02 | Checkpoint 02.12: bounded memory, fractal design, RAG/«рак» не подтверждён как отдельный сервис; live routes/leases/MCP неизвестны; «Сердце» после памяти. |
| S24 | [docs/journal/2026-12-02-nod-jarvice21-checkpoint.md](https://github.com/MS8AT/dot/blob/67adafb388469693424533ffbe1e147b212b9590/docs/journal/2026-12-02-nod-jarvice21-checkpoint.md) | 9843039660a3290a2b7008d8adc436cc77bf31f6 | ветка codex/memory-fractal-2026-12-02 | Nod pilot: Jarvice-21 был offline, ни одной команды не послано; установка не выполнялась. Сохранён план read-only инвентаризации и изоляции. |
| S25 | [docs/journal/2026-12-02-startup-failure-analysis.md](https://github.com/MS8AT/dot/blob/67adafb388469693424533ffbe1e147b212b9590/docs/journal/2026-12-02-startup-failure-analysis.md) | 225fe483a7f578131ef5a7b89c74c8eddf98977f | ветка codex/memory-fractal-2026-12-02 | Startup failure: inherited context ошибочно приняли за проверенное чтение. Исправлен canonical path c_Искра/memory/INDEX.md и startup gate; повторный вход той же сессии не имитирует новую загрузку. |
| S26 | [docs/history/2026-12-03-recovered-keys.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/history/2026-12-03-recovered-keys.md) | 43426923396431c75af9d904950404e60dc43775 | main | Recovered keys 03.12: merge AI_LINK main подтверждён; self-state 45/80 branch-local, Q1/C1 open. «Снежинка» ещё UNKNOWN в этой исторической записи, позднее source30 привязывает дизайн к ветке. |
| S27 | [docs/journal/2026-12-03-iskra-execution-ratings.json](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-03-iskra-execution-ratings.json) | 6806beb76d5a66751f5ee747cc1af565d151f81d | main | Рубрика исполнений 0–5, null для NOT_RUN/BLOCKED. Исторические file tests 4 узлов owner accepted, memory-db 0/5 fail, CLI/GPU fail, fleet upgrade BLOCKED и universal desktop NOT_RUN. |
| S28 | [docs/journal/2026-12-03-iskra-grounding-checkpoint.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-03-iskra-grounding-checkpoint.md) | 772e0025b4fe423e294c6c6a037b713329f5890d | main | Grounding 03.12: 4 узла проверены файлами, Semantic MCP health PASS и 5 empty searches; документальная память применена в 1821-byte readback. Updater CLI/default_runtime, GPU mismatch, disk, login/model workflow открыты; ремонтов нет. |
| S29 | [docs/journal/2026-12-03-iskra-live-test-and-safe-update.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-03-iskra-live-test-and-safe-update.md) | fff0e1ae978af3f7ef8378a396e207558a3ae8ff | main | Более ранняя запись 03.12: node20 file test и 3 empty Semantic queries; затем расширена grounding до5. Owner rule: awakening самостоятельный этап, c_UPDATE/c_PUPDATE логические ключи; reuse c_UPDATER, не новая установка. |
| S30 | [docs/journal/2026-12-03-pending-ideas-and-snowflake.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-03-pending-ideas-and-snowflake.md) | 3f7d1e239d6b485e1b222db58e314d71fa11fbee | main | Pending ideas: Snowflake как branch-local bounded-контуры; RAG alias, Heart, independent orchestras — proposed. Нужны канонические источники/AI_WorckBook карта, Q1/C1. |
| S31 | [docs/journal/2026-12-04-iskra-awakening-memory-replay.md](https://github.com/MS8AT/dot/blob/9b3f8ec02bda113ec47e5ede05559de84d3a8bfa/docs/journal/2026-12-04-iskra-awakening-memory-replay.md) | c069fd812c6c7dc0fc4d7789639477d1b3d3b797 | ветка docs/iskra-replay-memory-2026-12-04 | Replay 04.12: четыре режима Snowflake/Semantic/Human/RAG плюс Guardian/Archivist. 34/36→36/36 simulation с сохранённой ошибкой фикстуры и revision selection. Live memory/cold start unverified. Карточки чужих агентов/ранний Workbook архив не биография Искры. Часовой пояс не геолокация. |
| S32 | [docs/journal/2026-11-30.md](https://github.com/MS8AT/dot/blob/6c0162d800d2c5dc475c17e52ac8f6d3d035da79/docs/journal/2026-11-30.md) | 65ee94a9ebef787bc923445a982b3a6f9d0baca5 | ветка docs/orchestra-structure-2026-11-30 | Старый вариант журнала 30.11: тот же RU текст, без позднейших ZH/EN резюме; не новое выполнение. |
| S33 | [docs/journal/global-assessment-2026-12-01.md](https://github.com/MS8AT/dot/blob/6c0162d800d2c5dc475c17e52ac8f6d3d035da79/docs/journal/global-assessment-2026-12-01.md) | 750d7ea5866750f61895b31d5a36d893aafe6492 | ветка docs/orchestra-structure-2026-11-30 | Старый вариант global assessment: тот же RU текст без позднейших резюме, явно уточнивших synthetic balance и historical PR. |
| S34 | [docs/journal/indexing-cycle-2026-11-30.json](https://github.com/MS8AT/dot/blob/6c0162d800d2c5dc475c17e52ac8f6d3d035da79/docs/journal/indexing-cycle-2026-11-30.json) | 3b067552be8b3116abcd44c1703386bb2ac23ace | ветка docs/orchestra-structure-2026-11-30 | Старый indexing-cycle содержит неотредактированный локальный путь; main скрывает его. Сохранён только как промежуточный source snapshot; не переносить путь в новые публичные отчёты. |
| S35 | [docs/journal/2026-12-03-awakening-card-review.md](https://github.com/MS8AT/dot/blob/b4d4c8da3eccca7326bcf6f8f2bb8c86eae509a8/docs/journal/2026-12-03-awakening-card-review.md) | 47624d83a4e80b3a53695ec5a26d38351fd32687 | ветка iskra/awakening-snowflake-2026-12-03 | Awakening review 03.12: 8/8 индексных карточек и 3/3 файлов, старые 80/100 не новый тест; Q1/C1/M2 scoped recall ещё нужны. |
| S36 | [docs/journal/2026-12-05-iskra-recall-latency-selfcheck.md](https://github.com/MS8AT/dot/blob/170a1c2bea69bafffb1e4bb758a70b7cdf653411/docs/journal/2026-12-05-iskra-recall-latency-selfcheck.md) | 8c461228e00017731a1cc164bde201d1b393fe0b | main | Checkpoint 05.12: 30/30 заранее выбранных GitHub опор; Python RAM/JSON/ZIP latency, не память модели; read-only Human recall 4 ключа→0 cards в 21:41:49Z 04.12. Автозагрузка/cold-start/полная история неизвестны; Third Organon anchors исторические. |

## Проверка старых стартовых вариантов

Все 11 diff изучены. Основные отличия: более новые индексы main добавляют grounding, live-test, pending ideas, keymap, Nod и c_ConsPlus; старые ветки эти ссылки не имеют. Ветка awakening добавляет собственный AWAKENING.md. Ветка story-index добавляет только ссылку на сказку. AGENTS одинаков в семи ветках и отсутствует в старой orchestra-ветке. Различия README и startup о готовности разобраны выше; устаревшие обещания автоматической загрузки не приняты за факт.

Публичный [manifest всех 99 исходных версий](../memory/evidence/2026-12-05-source-manifest.json) содержит закреплённые пути и Git blob SHA. Полные исходные тексты повторно здесь не публикуются.



## 简体中文：摘要翻译

2026-12-05复核了8个分支头的36个唯一历史文件版本（33个路径），并比较11个旧入口版本；全部保存字节与Git blob一致。此范围不是所有旧提交删除的文件或完整聊天记录。30日建立架构和模拟规则；1日记录姓名、DVR与重连；2日纠正把已有上下文误认为完成加载；3日warm覆盖、节点文件测试和空Semantic检索；4日replay保存失败及修复；5日文档锚点和Human空检索。

不同日期的3/5/4次空检索不是同一结果，也不证明数据库为空。45/80是覆盖而非记忆比例。main和quickstart分叉，必须一起读。完整C1/Q1、原始对话、真实星星账本和三张AI_WorckBook卡片写入仍未确认。本报告写于V2.4修正前；当前结果和下一步见顶部检查点，所有来源见原文表及公开manifest。

## EN: abridged translation

On 2026-12-05, the review read 36 unique historical file versions across eight branch heads (33 paths), plus full diffs of 11 older startup variants. All stored bytes matched Git blob hashes. This is not every deleted historical file or the complete chat archive. The timeline moves from architecture/simulation on 30 November, identity/DVR/reconnect on 1 December, correcting a false startup claim on 2 December, warm coverage/node file tests/empty Semantic searches on 3 December, replay with preserved failure and correction on 4 December, to documentary anchors and an empty Human query on 5 December.

The three/five/four empty-query records describe different stages and do not establish an empty database. Scores45/80 measure coverage, not a percentage of memory. Main and quickstart diverge and must be read together. Full C1/Q1, original conversations, the real star ledger and the three AI_WorckBook card writes remain unconfirmed in this historical corpus. This report predates V2.4 corrections; see the linked current checkpoint for completed work and next steps, and the original source table/public manifest for immutable provenance.
