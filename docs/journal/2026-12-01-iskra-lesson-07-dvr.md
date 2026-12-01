# Урок Искры № 7: DVR → Dewiar

Дата: 1 декабря 2026. Начало: 14:52 UTC. Сверка завершена: 15:02 UTC. Исполнитель: Искра. Объём: чтение источников, без установки и запуска. Статус: **CHECKED_NOW / OWNER_CONFIRMED / LIVE_NOT_RUN**.

## Что, как и к чему пришли

| Шаг | Что сделано | Результат |
|---|---|---|
| 1 | Сверила общий индекс и индексы Искры и WorckBook. Сохранила исходный ключ `DVR`. | Проверила буквальный ключ, подстроку в названиях и варианты `DWR` и `Dewiar`. Совпадения в lock-файлах не помогли; часть поиска по коду неполная. |
| 2 | Проверила два репозитория в GitHub; Создатель подтвердил, что именно их имел в виду. | В контуре Искры `DVR` ведёт к [копии приложения](https://github.com/MS8AT/dewiar-app) и [патчам MS8AT8DEwiar](https://github.com/MS8AT/MS8AT8DEwiar). Это ключ проекта, не официальная расшифровка названия. |
| 3 | Прочитала [README приложения](https://github.com/MS8AT/dewiar-app/blob/main/README.md) и [совместимость интеграции](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/WORKBOOK_INTEGRATION.md). | Базовое приложение: голос, персонажи, память, фоновые задачи и выбор локальной или облачной модели. Патчи — отдельный комплект, не обновление приложения целиком. |

## Что запомнила

- [PATCH-019](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-019/README.md): подключает уже существующую Human Memory на чтение; новая база не нужна.
- [PATCH-038](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-038/README.md): сохраняет исходную расшифровку; подмена слов требует уточнения и не превращается в команду.
- [PATCH-039](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-039/README.md): читает каталог WorckBook и существующий Manager, даёт ограниченное управление уже существующей задачей только с отдельным разрешением. Не создаёт очередь, не выдаёт новые задачи и не запускает модель.
- Проверка от 29 октября подтверждает историческое подключение клиента, операции чтения и отказ в записи без допуска. Она не доказывает нынешнюю установку, актуальную совместимость, живой запуск модели или успешное управление рабочей задачей.

## Самооценка ученицы: 4/5

Правильно вернулась к исходному ключу и отличила приложение от патчей. Сняла балл: слишком долго искала присланную ссылку в чате и спросила, где искать, уже после того как нашла подходящие репозитории. В следующий раз сначала открываю оба кандидата и показываю, чем каждый подтверждается. Это оценка урока, не начисление звёзд.

## Перепроверка

- **Учитель, независимый просмотр документации: PASS.** Сверены приложение, три патча и датированная проверка. Уточнение: соединение и проверка доступности Human Memory не доказывают, что прочитаны реальные данные памяти пользователя. Совместимость проверялась только для указанных клиентов, не для новых версий или полного обновления.
- **Мастер, независимая проверка границ урока: ПРИНЯТО.** Ключ и оба источника подтверждены. Текущая установка, использование модели, звук и управление реальной задачей этим уроком не проверены.
- Обе оценки получены в отдельных обзорах материалов. Штатные сервисы Учителя и Мастера и рабочий контур AI_LINK не запускались.

Следующий урок по плану: восстановление по одному ключу в отдельном контексте. Ручной поиск уже прошёл, автоматическое подключение рабочей памяти не подтверждено.

## 简体中文：第 7 课，DVR → Dewiar

2026 年 12 月 1 日，14:52–15:02 UTC。执行者：Iskra。仅阅读资料，未安装或运行。**CHECKED_NOW / OWNER_CONFIRMED / LIVE_NOT_RUN**。

1. 核对 Iskra 和 WorckBook 索引。保留原始关键词 `DVR`，尝试按字面、名称子串及 `DWR`、`Dewiar` 变体查询。锁文件中的命中无关，部分代码搜索结果不完整。
2. 创建者确认指的是 [应用分支](https://github.com/MS8AT/dewiar-app) 和 [独立补丁仓库](https://github.com/MS8AT/MS8AT8DEwiar)。`DVR` 是本项目的检索关键词，不是官方缩写。
3. 阅读 [应用说明](https://github.com/MS8AT/dewiar-app/blob/main/README.md) 和 [集成兼容性](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/WORKBOOK_INTEGRATION.md)。应用支持语音、角色、记忆、后台任务和本地或云端模型；补丁是独立组件，不是完整升级。
4. [PATCH-019](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-019/README.md) 只读访问现有 Human Memory，不新建数据库。[PATCH-038](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-038/README.md) 保留原始转写，修改词语须先澄清，不能直接执行。[PATCH-039](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-039/README.md) 读取现有目录和任务管理器，仅经单独批准才能有限地控制现有任务；不建队列、不派发新任务、不运行模型。
5. 10 月 29 日的历史记录证明客户端连接、读取和拒绝未经批准的写入；不能证明当前安装、当前兼容性、实际模型运行或真实任务控制。

**自评 4/5。** 虽然保留了原始关键词并区分了应用与补丁，但在聊天中查找链接耗时过长，且找到候选仓库后又询问查找位置。下次先打开两个候选并说明证据。此评分不是星星奖励。

**教师：通过。** 独立核对文档；连接和健康检查不等于读取了真实用户记忆，兼容性仅限已测试客户端。**导师：通过。** 确认关键词和两处来源；未核查当前安装、模型、实际音频或真实任务控制。两次独立审阅未启动正式的教师、导师或 AI_LINK 服务。

下一课：在独立上下文中仅凭关键词恢复两个链接。手动查找已通过；工作记忆自动连接尚未确认。

## English: Lesson 7, DVR → Dewiar

1 December 2026, 14:52–15:02 UTC. Learner: Iskra (performed the source review). Source reading only; no installation or launch. **CHECKED_NOW / OWNER_CONFIRMED / LIVE_NOT_RUN**.

1. Checked the Iskra and WorckBook indexes. Kept the original `DVR` key, searched literally and by name substring, and tried `DWR` and `Dewiar`. Lockfile matches were irrelevant; some code-search results were incomplete.
2. The Creator confirmed the [application fork](https://github.com/MS8AT/dewiar-app) and the [separate patch repository](https://github.com/MS8AT/MS8AT8DEwiar). `DVR` is our lookup key, not an official acronym.
3. Read the [application README](https://github.com/MS8AT/dewiar-app/blob/main/README.md) and [integration evidence](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/WORKBOOK_INTEGRATION.md). Dewiar provides voice, characters, memory, background jobs and local/cloud models. The patches are separate modules, not a full upgrade.
4. [PATCH-019](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-019/README.md) reads existing Human Memory without adding a database. [PATCH-038](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-038/README.md) preserves the raw transcript and requires clarification before lexical changes can be acted upon. [PATCH-039](https://github.com/MS8AT/MS8AT8DEwiar/blob/main/patches/PATCH-039/README.md) reads the existing catalog and Manager; narrow control of an existing task requires separate approval. It adds no queue, dispatches no new task and runs no model.
5. The October 29 record confirms historical client connection, reads and refusal of an unapproved write. It does not confirm the current installation, current compatibility, real inference or control of a real task.

**Self-grade: 4/5.** I retained the original key and distinguished app from patches, but looked too long in chat and asked where to look after finding relevant repositories. Next time I will open both candidates first and explain the evidence. No stars are awarded by the grade.

**Teacher: PASS.** Independent source review. Connection/health checks did not establish real user-memory retrieval; compatibility applies only to tested clients. **Master: ACCEPTED.** The key and both sources are confirmed; current installation, model use, real audio and actual task control were not tested. No native Teacher, Master or AI_LINK service ran for these reviews.

Next lesson: recover both links from just the key in a separate context. Manual retrieval passed; automatic connection to working memory is unverified.
