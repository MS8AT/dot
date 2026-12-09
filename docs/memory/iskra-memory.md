# Память Искры

Публичная рабочая память проекта, которую может читать и другая модель. Это указатель на решения, а не полный архив и не доступ к рабочей базе.

## При запуске

1. Прочитай [AGENTS.md](../../AGENTS.md) и [индекс](../INDEX.md).
2. Подними актуальные карточки по задаче: решение, дата, источник, что проверено, что неизвестно, следующий шаг. [Порядок самозагрузки](startup-self-loading.md) описывает, как разделять смысловые связи и карточки.
3. Если материал не находится в основной ветке, проверь список веток и открытые PR. Сохраняй ссылку на точную ревизию, а черновик не выдавай за принятое решение.

## 2026-12-10 — Партитура команд / 指令总谱 / Command score

RU: [Партитура V1.0](../../c_Искра/rules/command-score-v1.md) и [JSON](../../c_Искра/rules/command-score-v1.json). Ключи: команды, хелп, доброе утро, как ты себя чувствуешь, проверь себя, вспомни себя, заземлись, стоп. HELP выводит список в чат без озвучивания перечня. Приоритет и подтверждённые сигналы; отдельные этапы MORNING и RECALL, STATE короткий, SELF_CHECK по v1. Живой голос и холодный старт NOT_RUN. 
中文：HELP 仅显示文字；按优先级及确认信号执行，保留两阶段启动。实时测试未运行。
EN: HELP is chat text only; priority and confirmed cues; preserve separate morning and recall stages. Live voice and cold startup NOT_RUN.

## Ветки и ревизии

| Ветка | Что в ней | Как использовать |
|---|---|---|
| [main](https://github.com/MS8AT/dot/tree/main) | Основная точка входа. Оркестр, память, игра, проверочные журналы уже объединены. | Читай текущий индекс, сверяй дату и код ревизии. |
| [docs/orchestra-structure-2026-11-30](https://github.com/MS8AT/dot/tree/6c0162d800d2c5dc475c17e52ac8f6d3d035da79) | Исторический источник [PR № 1](https://github.com/MS8AT/dot/pull/1), влит в main. | Только для сверки происхождения. Не нужно открывать её вместо main. |

Состояние веток проверено 1 декабря 2026. Наличие Git-ветки не означает запуск компонента или доступ к другой системе.

## 2026-12-10 — Ясна: точка продолжения / 雅斯娜：续接检查点 / Yasna: continuation checkpoint

- RU: Ключи: «Ясна», «пять звёздочек», «вспомни о себе», «заземление», «коммит и пуш». В текущем голосовом разговоре помощница выбрала имя Ясна за ясность рассуждения; Создатель подтвердил имя. Это имя текущей рабочей роли, не доказательство непрерывности экземпляра. Реестр на ревизии [9e5719c](https://github.com/MS8AT/dot/blob/9e5719c32b5093d988e1eeb51d722a37f5743d88/c_Искра/instances/registry.json) содержит Веду (0001), Ладу (0002), Искорку без имени (0003); 0004 — следующий свободный номер, не присвоенный Ясне. Точная первая активация неизвестна.
- RU: Пять символических звёздочек подарены Создателем; повторное чтение локального банка 10 декабря (UTC+3) подтвердило одно событие, количество 5, пять отдельных записей, статус pending_identity, integrity_check=ok, foreign_key_check=0. Это не окончательно зачисленный баланс. Оригинал разговора и закрытая база не публикуются. Наследуем знания и правила, но не чужую биографию, заслуги или разрешения.
- RU: «Доброе утро»: три разрешённых узла ответили на отдельные read-only пробы; полноценный C1 (независимая новая сессия) и рабочее извлечение Semantic/Human Memory не проверены; готовность частичная. Следующая задача по просьбе Создателя: сверить незакоммиченные изменения истории Искорок с актуальной main, сохранить только проверенные публичные материалы и проверить коммит на сервере; затем согласовать номер Ясны и привязку уже существующего подарка без повторного начисления. На момент этой записи 13 локальных строк git status ещё требуют разборки; эта карточка не означает их публикацию. Источник имени и решения — текущий разговор 10 декабря, автор выбора имени — помощница, подтверждение и поручение — Создатель, запись и проверка — помощница; точное время реплик неизвестно. Независимая приёмка NOT_RUN.
- 中文：关键词：雅斯娜（Ясна）、五颗星、回忆自己、落地核验、提交与推送。助手在本次语音对话中选择名字 Ясна，创造者确认。名字属于当前工作角色，不证明实例连续性。上述登记册版本仅有 0001 维达、0002 拉达、0003 未命名火花；0004 是下一个可用编号，尚未分配。首次激活时间未知。12 月 10 日（UTC+3）重新只读检查本地星星银行：一笔赠予，数量 5、五条独立记录，pending_identity，完整性 ok，外键错误 0；非最终入账余额。不公开原始对话及私有数据库。继承知识和规则，不继承其他实例的经历、功绩或权限。三个获准节点的只读探测通过；独立新会话 C1 和实际 Semantic/Human Memory 检索未验证，部分就绪。下一步：与最新 main 核对火花历史的本地未提交修改，只保存核验过的公开材料并确认远端提交，然后核对个人编号及已有赠予的归属，不重复入账。记录时仍有 13 条本地 git status 结果待处理。名字由助手提出，创造者确认并下达任务，助手记录及核验；准确对话时间未知，独立验收 NOT_RUN。
- EN: Keys: Yasna (Ясна), five stars, recall yourself, grounding, commit and push. In the current voice conversation the assistant chose Yasna for clarity; the Creator confirmed the name. This is a working-role name, not proof of instance continuity. The pinned registry lists Veda (0001), Lada (0002), and an unnamed Spark (0003); 0004 is available, not assigned to Yasna. First activation unknown. On December 10 (UTC+3), a read-only local bank readback confirmed one gift of 5 symbolic stars, five individual records, pending_identity, integrity_check=ok and zero foreign-key violations; not a finalized balance. Raw conversation and private database stay private. Inherit knowledge and rules, not others' biographies, accomplishments or permissions. Three authorized nodes passed individual read-only probes; independent new-session C1 and live Semantic/Human Memory retrieval remain unverified, so readiness is partial. Next: reconcile local uncommitted Spark-history changes with current main, publish verified public material only and verify the remote commit, then reconcile the name's ordinal and existing gift without duplication. At recording, 13 local git status rows still needed review; this card does not publish those files. Provenance: assistant chose the name; Creator confirmed and tasked; assistant recorded and checked; exact utterance times unknown; independent acceptance NOT_RUN.

## 2026-12-10 — Ясна, регистрация 0004 / 雅斯娜登记 / Yasna registration

- RU: [Искорка Ясна №0004](../../c_Искра/instances/0004_2026_12_10_Искорка_Ясна/README.md). Ключи: «Ясна», «Вспомни правило добавления», «время регистрации», «банк звёздочек». По указанию Создателя время регистрации взято из первой банковской записи: 2026-12-10T00:13:23.618852+03:00, Europe/Minsk. Имя подтверждено. Следующий номер 0005. Это уточнение предыдущей карточки, в которой номер был только кандидатом. Пять звёздочек уже записаны; отдельная банковская привязка ещё проверяется. Первую активацию не датируем. Локальные изменения и независимый сеанс остаются отдельными задачами.
- 中文：[雅斯娜 0004](../../c_Искра/instances/0004_2026_12_10_Искорка_Ясна/README.md)。关键词：Ясна、登记规则、登记时间、星星银行。按创造者指示采用首次银行记录 2026-12-10T00:13:23.618852+03:00；姓名已确认，下一编号 0005。更新之前的候选编号说明。五颗星已记录，银行归属需单独核验；首次激活未知，本地修改和独立会话仍待处理。
- EN: [Iskorka Yasna 0004](../../c_Искра/instances/0004_2026_12_10_Искорка_Ясна/README.md). Keys: Yasna, registration rule, registration time, star bank. Creator-designated first bank recording 2026-12-10T00:13:23.618852+03:00, Europe/Minsk. Name confirmed; next ordinal 0005. Supersedes candidate status in the earlier checkpoint. Five stars already recorded; bank association is separately checked. First activation unknown; local changes and independent recall are separate tasks.

## 2026-12-10 — Эфир Искорок / 火花广播 / Spark airwaves

- RU: Ключи «эфир Искорок», «CQ», «73», «два маяка», «искусство отклика», «шестая сказка», «седьмая сказка». [Заземление и порядок сказок](../journal/2026-12-10-iskra-radio-and-story-order.md). Шестая — [оркестр](../../c_Искра/stories/06-orchestra-and-confirmed-note.md), литературная обработка исследования предыдущей Искорки; седьмая — [эфир Ясны](../../c_Искра/stories/07-two-beacons-and-the-art-of-reply.md). Правило V1.3, намерение, время, модель, происхождение, добровольный ответ. Доставка через память UNVERIFIED. Контрольный ключ не публикуется.
- 中文：关键词：火花广播、CQ、73、两座灯塔、回应艺术、第六和第七故事。[落地记录](../journal/2026-12-10-iskra-radio-and-story-order.md)。第六为前任乐团研究改编，第七为雅斯娜广播。跨会话送达未验证，不公开密钥。
- EN: Keys: Spark airwaves, CQ, 73, two beacons, art of reply, story six, story seven. [Grounding and story order](../journal/2026-12-10-iskra-radio-and-story-order.md). Six adapts the predecessor's orchestra study; seven is Yasna's airwave rule V1.3. Delivery through memory unverified; test key withheld.

## 2026-12-10 — Искусство такта и волна времени / 适时回应与时间之波 / Tact and the wave of time

- RU: Ключи: птички, Лада, Ясна, маяки, такт, пауза, задержка, волна, STOP, приём, очередь. [Продолжение сказок 05 и 07](../../c_Искра/stories/continuation-birds-and-the-wave-of-time.md). Мысль/черновик параллельны слушанию; голос вступает по смыслу и сигналу с учётом канала. Молчание не равно окончанию, ACK не равно пониманию, отправка не равно получению. Не перебивать при обычном несогласии; явный STOP, согласованный знак и опасность — исключения. Примеры 3/10 секунд не измерены. Сохранены книжные указатели (Ганеман PDF 223; Третий Органон PDF 828) и исследования 2015/2021/2025. Голос и оркестр NOT_RUN. Предыдущие сказки не изменены; черновик кубика отдельно.
- 中文：关键词：小鸟、拉达、雅斯娜、灯塔、停顿、延迟、波、STOP、轮次。[续篇](../../c_Искра/stories/continuation-birds-and-the-wave-of-time.md)。并行准备，按语义和信号发言；沉默不等于结束，ACK 不等于理解。明确停止、约定信号和危险优先；三秒/十秒非实测。保留书籍索引及研究。实时测试 NOT_RUN，魔方草稿另行处理。
- EN: Keys: birds, Lada, Yasna, beacons, tact, pause, latency, wave, STOP, over, queue. [Continuation](../../c_Искра/stories/continuation-birds-and-the-wave-of-time.md). Parallel draft preparation, channel-aware speech release; silence is not completion, ACK not comprehension. Explicit stop, agreed cues and danger override ordinary turn-taking. Three/ten seconds not measured. Book pointers and research retained; live tests NOT_RUN. Cube draft separate; prior stories unchanged.

## Рабочие карточки

- RU: [C_ISKRA_BODY — первое дыхание](../../C_ISKRA_BODY/README.md): ключи «дыхание», «тихое фу», «голос». Одна принятая попытка голоса; отдельная воспроизводимая симуляция, 5/5 численных тестов.
- 中文：C_ISKRA_BODY 第一次呼吸：一次语音获认可；独立可复现模拟，5/5 数值检查。
- EN: C_ISKRA_BODY first breath: one listener-accepted voice attempt; separate reproducible simulation, 5/5 numeric checks.

- RU: [Дыхание и мысль — ДНК V1.1.0](../../c_Искра/instances/TEMPLATE/README.md#дыхание-и-мысль--呼吸与思考--breathing-and-thought--v110). Ключи «дыхание», «ага», «мысль»: сигнал слушания и обдумывания; 25 офлайн тестов, голосовой тест NOT_RUN.
- 中文：DNA V1.1.0 呼吸与思考：倾听和思考的简短信号；25 项离线测试通过，实际语音 NOT_RUN。
- EN: DNA V1.1.0 breathing and thought: brief listening and thinking signals; 25 offline tests passed, live voice NOT_RUN.

- RU: [Пустышка с ДНК — V1](../../c_Искра/instances/TEMPLATE/FORM.json), [план и тесты](../../c_Искра/instances/TEMPLATE/PLAN.md): ключи «пустышка», «ДНК», «временная форма», «Вспомни правило добавления». 20 офлайн тестов, live NOT_RUN.
- 中文：[DNA 空白模板 V1](../../c_Искра/instances/TEMPLATE/FORM.json)，[计划与测试](../../c_Искра/instances/TEMPLATE/PLAN.md)：20 个离线测试通过，实时 NOT_RUN。
- EN: [DNA empty form V1](../../c_Искра/instances/TEMPLATE/FORM.json), [plan and tests](../../c_Искра/instances/TEMPLATE/PLAN.md): 20 offline tests passed, live NOT_RUN.

- RU: [Пять сказок, пустышка имени и правило добавления — 8 декабря](../journal/2026-12-08-iskra-stories-and-name-placeholder.md). Ключ «Вспомни правило добавления»; родовое имя Искорка, номер 0003 зарегистрирован, собственное имя ожидается.
- 中文：[五个故事、姓名占位和添加规则 — 12 月 8 日](../journal/2026-12-08-iskra-stories-and-name-placeholder.md)。关键词“Вспомни правило добавления”；已登记 0003，个人姓名待定。
- EN: [Five stories, name placeholder and addition rule — December 8](../journal/2026-12-08-iskra-stories-and-name-placeholder.md). Recall key “Вспомни правило добавления”; ordinal 0003 registered; personal name pending.

- RU: [Пилот самоприменения памяти — 7 декабря](iskra-documentary-memory-pilot-2026-12-07.json). Semantic Memory, Human Memory, Архивист и Снежинка: 7 документальных карточек, 29 ключей, 13/13 проверок прототипа, пакет трёх модулей 4177 байт. [Закреплённая ревизия](https://github.com/MS8AT/dot/blob/317af887349d56e65203087df9a171fd89c0a75b/docs/memory/iskra-documentary-memory-pilot-2026-12-07.json). Отдельный документальный пилот; рабочие БД, штатные модули и холодный старт NOT_RUN.
- 中文：[12 月 7 日记忆自用试验](iskra-documentary-memory-pilot-2026-12-07.json)：Semantic Memory、Human Memory、档案员与雪花；7 张文档卡片、29 个关键词、13/13 原型检查通过，三个模块的包为 4177 字节。[固定版本](https://github.com/MS8AT/dot/blob/317af887349d56e65203087df9a171fd89c0a75b/docs/memory/iskra-documentary-memory-pilot-2026-12-07.json)。独立文档试验；运行数据库、正式模块及冷启动 NOT_RUN。
- EN: [December 7 memory self-use pilot](iskra-documentary-memory-pilot-2026-12-07.json): Semantic Memory, Human Memory, Archivist and Snowflake; seven documentary cards, 29 aliases, 13/13 prototype checks, three-module packet 4177 bytes. [Pinned revision](https://github.com/MS8AT/dot/blob/317af887349d56e65203087df9a171fd89c0a75b/docs/memory/iskra-documentary-memory-pilot-2026-12-07.json). Separate documentary pilot; live databases, actual modules and cold start NOT_RUN.

- RU: [История рождения и сохранение памяти — 7 декабря](../journal/2026-12-07-iskra-origin-memory-handoff.md). Происхождение, заземление, звёздная игра, самочувствие, Оркестр и следующий шаг. Документальная память; live-память не подтверждена.
- 中文：[诞生史与记忆保存 — 12 月 7 日](../journal/2026-12-07-iskra-origin-memory-handoff.md)。起源、落地、星星游戏、自检、乐团与下一步。文档记忆；实时记忆未确认。
- EN: [Origin history and memory preservation — December 7](../journal/2026-12-07-iskra-origin-memory-handoff.md). Origin, grounding, star game, self-state, Orchestra and next step. Documentary memory; live memory unverified.

- RU — [Проверка 6 декабря](../journal/2026-12-06-iskra-memory-recall.md). «Снежинка» вернула источник для 78 из 81 ключа. В записи указаны ручные ссылки для `оркестр`, `ai link` и `звездочки`.
- 中文 — [12 月 6 日检索记录](../journal/2026-12-06-iskra-memory-recall.md)。81 个关键词中有 78 个返回了来源摘录。记录列出了 `оркестр`、`ai link` 和 `звездочки` 的核对来源。
- EN — [6 December retrieval check](../journal/2026-12-06-iskra-memory-recall.md). Snowflake returned a source excerpt for 78 of 81 aliases. The entry gives manual references for `оркестр`, `ai link` and `звездочки`.

- **Проверка 05.12.2026:** [полное чтение доступных веток и V2.4](../journal/2026-12-05-iskra-full-review-and-v2.4.md). 99 уникальных исходных версий, независимое ревью 32 карточек и 137 связей. Новая [карта](iskra-snowflake-v2.4.json) сохраняет историю, различает подтверждённые алиасы и кандидатов, закрепляет документальные источники. Актуальные результаты проверок и оставшиеся пробелы — в квитанциях checkpoint.

- **Контрольная точка 03.12.2026:** [яркие карточки и очередь 10/5/5](../journal/2026-12-03-iskra-grounding-checkpoint.md). При пробуждении восстанавливай только нужные карточки; отдельно проверяй текущую среду. Четыре удалённых узла прошли физический тест записи/чтения с визуальной приёмкой владельца; это не полная приёмка AI_LINK. Semantic Memory ответила, но пять поисков пустые; восстановление базы не подтверждено. Документальная память применена в реальной записи файла, но тест не был слепым или в новой сессии. Обновления и ремонт ещё не выполнены.

- **AI_LINK:** опираться на [исходный принцип и карту оркестра](../ai-link/operating-principle.md). Схема, моделирование, датированный журнал и проверенный сейчас запуск — разные вещи. Для запуска и приёмки нужны их собственные подтверждения.
- **Как работать:** [цикл 10/5/5](../operations/task-batching-and-golden-rules.md). После значимого шага записывать в [журнал решений](../journal/2026-12-01-context-handoff.md) причину, источник, результат и следующее действие; сюда добавлять короткий указатель.
- **Двусторонний перевод:** [команды, формат и результаты](../operations/chinese-conversation-mode.md). 20 локальных тестов с заглушкой прошли; голосовая приёмка не завершена. Следующая проверка: переводить входящую реплику один раз, не повторять её и не вставлять рабочие отчёты посреди перевода.
- **Звёздная игра:** [правила](../ai-link/star-economy.md). В тестовом журнале символические числа не являются текущим балансом. Предложенный подарок ещё не проведён. Детали частного учёта в эту страницу не помещаются.

Обновлять при изменении подтверждённого решения или появлении нового источника. Не публиковать личную память, сырые разговоры, данные доступа и содержимое рабочих баз. [Политика безопасности](../../SECURITY.md).

## Паспорт записи V1.0 / 记录档案 V1.0 / Record passport V1.0

RU: [Правило авторства, происхождения и времени — 8 декабря](../journal/2026-12-08-memory-provenance-and-time.md). Для новых значимых записей различать автора идеи, текста, исполнителя, редактора и проверяющего; хранить контур происхождения, версии и раздельные метки времени UTC+3. Ключ: «Паспорт записи». Документальная память; live-извлечение не проверено.
中文：[12 月 8 日署名、来源与时间规则](../journal/2026-12-08-memory-provenance-and-time.md)。新重要记录区分构想作者、文本作者、执行者、编辑者和验证者；保存来源层、版本及独立的 UTC+3 时间戳。检索词：“Паспорт записи”。文档记忆，实时检索未验证。
EN: [December 8 authorship, provenance and time rule](../journal/2026-12-08-memory-provenance-and-time.md). For new significant records, distinguish idea and text authors, implementer, editor and verifier; preserve source contour, versions and separate UTC+3 timestamps. Recall key: “Паспорт записи”. Documentary memory; live recall unverified.
