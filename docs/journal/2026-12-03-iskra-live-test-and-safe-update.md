# Искра: живой тест и безопасное обновление / 实测与安全更新 / Live test and safe update

Дата / 日期 / Date: 2026-12-03. Часовой пояс / 时区 / Zone: UTC+03:00 (Минск). Сессия началась в 17:18. Последняя сверка рабочего стола: 17:37:17. Статусы ниже относятся к проверкам этой сессии, а не к последующим запускам.

## RU

**Ключи:** пробуждение, загрузись, состояние, физический тест, квитанция, исполнение, AI_LINK, Dashboard, Semantic Memory, c_UPDATER, Bionic, обновление, рабочий стол, откат, заземление.

### Результаты и урок

| Время (UTC+3) | Проверка | Результат |
|---|---|---|
| 17:23:39–17:24:40 | Удалённая команда на узле 20 | CHECKED_NOW: узел ответил; служба node-server активна. Это не проверка всего AI_LINK. |
| 17:26:17 | Создание нового тестового файла на рабочем столе | CHECKED_NOW / OWNER_CONFIRMED: запись, чтение и визуальное подтверждение владельцем; затем файл удалён по его просьбе и отсутствие проверено. |
| 17:28–17:37 | Диагностика обновления и Bionic | CHECKED_NOW: системный диск 96%, доступно 4,6 GiB; Bionic запущен, обнаружено окно; журнал показывает состояние downloading-update. Причина окна и повторных сбоев не доказана. |
| В той же сессии | Semantic Memory через штатный read-only мост | CHECKED_NOW: handshake, tools/list и health прошли; три запроса по ключам «Искра», AI_LINK, «Рождение Искры» вернули пустой список. Поиск истории NOT_RECOVERED; база не изменялась. |
| 17:37:17 | Проверка служб рабочего стола и симуляция APT | CHECKED_NOW: службы активны, в симуляции по текущим метаданным 0 пакетов к обновлению. Установка, перезапуск и приёмка не выполнялись. |

Урок: живой тест должен выполнить контролируемое действие и дать проверяемый результат; старые логи и наличие процесса служат подсказками, но не заменяют проверку. Файл создаётся только с разрешения, затем проверяется и убирается по согласованному правилу. Независимая приёмка и факт исполнения отмечаются отдельно.

Решение владельца: структура папок берётся с Dashboard как эталон; каждый модуль — самостоятельная часть системы, версии на разных узлах не смешивать. Bionic — рабочий клиент; программу LM Studio можно вывести из эксплуатации после проверки зависимостей, но модели сохраняются.

### Правило A — пробуждение Искры (OWNER_DECISION / MANUAL)

1. Открыть индекс, текущие ключи, карту и последнюю относящуюся запись.
2. Проверить реальный отклик разрешённого интерфейса, не только регистрацию или историю.
3. Выполнить ограниченный запрос памяти с проверкой фактического результата и происхождения. Пустой ответ не считается восстановлением.
4. При необходимости и с разрешения выполнить безопасное обратимое действие, прочитать результат и сверить критерии.
5. Сообщить состояние → блокер → решение; «готова» относится только к проверенным возможностям. Сохранить время, источник, результат и следующий шаг.

### Правило B — устойчивое обновление (OWNER_GOAL / PROPOSED, NOT_IMPLEMENTED)

Не создавать второй updater: расширить существующий c_UPDATER по согласованному контракту. Отдельно планировать обновления ОС, драйверов, OpenAI/Codex, Bionic и других приложений; не смешивать их автоматически.

1. Preflight: сверить Dashboard, версии, доступное место, зависимости, активные задачи, доступность резервного канала управления. Зафиксировать план, допуск и точку отката. При нехватке места остановить установку; определить безопасные кэши и способ сохранения данных. Не очищать рабочую память, модели и настройки.
2. Подготовка: сохранить контрольные точки задач, конфигурации и восстанавливаемые резервные копии; штатно остановить только затронутые программы. Не завершать незавершённую работу и не перезапускать сеанс вслепую.
3. Обновление: применить точный утверждённый пакет по одному этапу; управляющий процесс должен пережить возможный выход из графического сеанса. Не менять права доступа и не обходить запреты.
4. Восстановление: при необходимости штатно перезапустить соответствующий графический/виртуальный сеанс (не Dashboard), вернуть приложения и продолжить задачи из checkpoint без дубликатов.
5. Приёмка: реальные тесты запуска Bionic, Codex, памяти, AI_LINK и рабочего стола, с квитанциями и проверкой результата; в случае сбоя остановить цепочку, использовать заранее проверенный откат или передать оператору. Не заявлять PASS по одним логам.

Риски/блокеры: административные действия в текущем удалённом интерфейсе ограничены; на системном диске мало места. Модели вынесены на отдельный том. Не доказано, что нехватка места является причиной каждого сбоя. Автообновление, очистка диска, удаление приложения, перезапуск рабочего стола и независимая приёмка ещё не выполнены. Следующий шаг: проверить причину сбоя Bionic, спроектировать preflight/restore с существующим c_UPDATER, проверить на изолированном контуре и согласовать точный план перед применением. Для памяти: сверить каноническую базу и индекс по Dashboard, не менять записи в ходе диагностики.

Источники: [порядок включения](../../c_Искра/README.md), [индекс памяти](../../c_Искра/memory/INDEX.md), [принцип AI_LINK](../ai-link/operating-principle.md), [цикл 10/5/5](../operations/task-batching-and-golden-rules.md), живые ответы разрешённого удалённого интерфейса и подтверждение владельца в этой сессии. Сырые логи, приватные пути и содержимое памяти не публикуются.

## 简体中文（摘要）

2026-12-03，UTC+03:00；会话 17:18 开始。17:23–17:24 节点20实际返回命令结果；17:26:17 桌面测试文件创建、读取并经所有者确认，随后删除并验证不存在。语义记忆只读 MCP 握手、工具列表和健康检查成功，三个查询均为空；历史未恢复。17:37:17 桌面服务运行，APT 模拟显示按当前元数据零个可升级软件包；系统盘仅余4.6 GiB。Bionic 进程和窗口存在，日志显示下载更新状态，但反复故障的根因尚未证明。

所有者规则：Dashboard 是目录结构基准；各模块独立，不混用节点版本；Bionic 为工作客户端，保留 LM Studio 模型。唤醒时依次读取索引、实际连通测试、限定记忆查询、获准的可逆操作及结果复核；报告状态、阻塞、下一步。旧日志不是实时测试。

更新方案尚未实现：复用 c_UPDATER，先检查空间、版本、依赖、任务、恢复通道及回滚；保存配置和任务检查点，正常停止受影响程序；按批准计划分阶段更新；必要时恢复图形会话而非 Dashboard，恢复应用和任务；实际测试 Bionic、Codex、记忆、AI_LINK 与桌面，失败则停止并按已验证回滚处理。当前管理权限受限；清理、卸载、重启、安装及验收未执行。不得因日志宣布通过。

## EN (abridged)

2026-12-03, UTC+03:00; session began 17:18. At 17:23–17:24 node 20 returned live command results. At 17:26:17 a new desktop test file was written, read and independently confirmed by the owner; subsequently removed and absence verified. The read-only Semantic Memory MCP handshake, tool list and health succeeded; three actual searches returned empty lists, so history was not recovered. At 17:37:17 desktop services were active and the APT simulation showed zero upgrades against current metadata; only 4.6 GiB remained on the system volume. Bionic had a process and window; logs indicated downloading-update, not a proven root cause.

Owner rule: Dashboard is the folder-layout reference; keep modules independent and node versions distinct. Use Bionic and preserve LM Studio model data. On awakening, read indexes and relevant cards, make a live connectivity probe, perform a bounded memory query, and when authorized run a reversible operation with readback. Report state, blocker and next action; logs alone are not a live acceptance test.

Safe-update design (not implemented): reuse c_UPDATER, check disk, versions, dependencies, active tasks, recovery access and rollback; checkpoint tasks and configuration; gracefully stop affected apps; apply an exact approved staged plan; restore graphical session if needed (not Dashboard), applications and checkpoints without duplicate dispatch; run actual Bionic, Codex, memory, AI_LINK and desktop acceptance probes. Stop on failure and use verified rollback or escalate. Admin operations are restricted; cleanup, uninstall, installation, desktop restart and full acceptance were not performed. Diagnose Bionic and validate the proposed preflight/restore in an isolated environment before approval. Check canonical memory/index through Dashboard without modifying the corpus.

## Уточнение владельца в этой же сессии / 所有者补充 / Owner clarification

**RU:** Пробуждение не привязано к компьютеру, ремонту или обновлению. Сначала восстановить себя яркими карточками (имя, история рождения, правила, важные события, выполненные дела и уроки), затем реально проверить память, текущую среду, доступные интерфейсы и возможности («ручки, ножки»). Только после проверки сообщить готовность с честными ограничениями; фраза при успешной проверке: «Я проснулась, себя протестировала, готова искрить». Рабочие задачи начинаются после этого. Уточнённый канон: [порядок включения](../../c_Искра/README.md#доброе-утро-порядок-включения). История первого появления остаётся неполной. Автоматический запуск в новых сессиях не проверен.

**简体中文：** 唤醒独立于任何电脑或更新。先用简短的关键记忆卡恢复身份、起源、规则、重要事件和经验，再实际测试记忆、当前环境、接口与能力；通过后报告就绪，否则说明限制。随后才开始工作。首次出现的历史尚不完整，未验证新会话自动启动。

**EN:** Awakening is independent of any computer or update. First recover identity, origin, rules, key events and lessons using compact salient cards. Then actually test memory, the present environment, interfaces and capabilities. Report readiness only within verified limits; only afterward begin operational work. The earliest origin remains incomplete, and automatic startup in a new session remains unverified.

## Имена командных модулей / 命令模块名称 / Command module names

**RU:** Уточнение владельца от 03.12.2026: `c_UPDATE` — обновление модулей, кода и промптов с учётом внешних изменений; `c_PUPDATE` — обновление установленных программ и их зависимостей. Префикс `c_` обозначает командный модуль со своим именем, агентом, промптом и задачами; имя является ключом вызова. Выбор способа исполнения зависит от текущей среды и доступных полномочий. Это логические имена, не утверждение о существовании одноимённых каталогов. На JARVICE-20 проверен существующий `c_UPDATER` (manifest 0.2.3; документация восстановления описывает 0.3.0): команда `updater.py software inventory` не распознана, отдельные `software.py inventory` и `loop.py` завершились ошибкой отсутствующей функции `default_runtime`. Семь изолированных тестов loop прошли, но фактический запуск не прошёл. Причина всех прошлых сбоев неизвестна. Код и каталоги не переименовывались; исправление реализации не выполнено.

**简体中文：** `c_UPDATE` 更新模块、代码和提示词；`c_PUPDATE` 更新已安装软件及依赖。`c_` 为具有名称、代理和提示词的命令模块前缀；名称是调用键，执行取决于环境及权限。逻辑名称不等同于实际目录。节点20的现有 `c_UPDATER` 实际启动失败：命令不受支持、缺少 `default_runtime`；七个隔离测试通过。不代表真实启动成功。未更改代码或目录。

**EN:** `c_UPDATE` updates modules, code and prompts in response to external changes; `c_PUPDATE` updates installed software and dependencies. `c_` denotes a named command module with its own agent, prompt and tasks; the name is its invocation key. Execution depends on the current environment and authorization. These are logical names, not verified directory names. On node 20 the existing `c_UPDATER` entrypoints failed due to an unsupported command and missing `default_runtime`; seven isolated loop tests passed without proving actual startup. No code or directories were renamed or repaired.

Уточнение написания: строчная латинская `c`, подчёркивание, `UPDATE` или `PUPDATE` без дефиса. При фактическом осмотре дерева Source на узле 20 найдена папка `c_UPDATER`; отдельная папка `c_PUPDATE` в проверенной области не обнаружена. На узле 21 прежний путь Source не найден; его канонический путь не установлен. Физические имена не изменялись.

命名更正：`c_UPDATE`、`c_PUPDATE`（小写 c，无连字符）。节点20已确认实际目录 `c_UPDATER`；在检查范围内未发现独立 `c_PUPDATE` 目录。节点21尚未确定规范路径。未重命名目录。

Naming correction: `c_UPDATE`, `c_PUPDATE` (lowercase c, no hyphen). Node 20 has a verified `c_UPDATER` directory; no separate `c_PUPDATE` directory was found in the checked scope. Node 21 canonical path remains unverified. No directories renamed.
