# Task batching and golden rules

Статус: FROM_USER / CONCEPTUAL / SIMULATION-READY. Это рабочая формула проекта, не научный закон.

## Batch rule

- В очереди не держать больше 10 активных задач в одном рабочем пакете.
- За один execution cycle выполнять не больше 5 задач/шагов.
- После цикла остановиться на reconcile/recheck: статусы, evidence, blockers, receipts и next actions.
- Следующий пакет брать только после проверки предыдущего.
- Каждый цикл писать в `MS8AT/dot`: task_id, batch_id, timestamps, status, evidence, blocker и next_action.
- Не скрывать блокеры и не запускать бесконечный loop.

## Rule of Three

Три рабочих психотипа/роли:

1. **Инженер** — проектирует смысл, структуру и решение.
2. **Техник-электрик** — проверяет связи, питание/ресурсы, интерфейсы и сигналы.
3. **Механик** — проверяет физическое выполнение, состояние, поломки и восстановление.

Это функциональные роли, а не научная диагностика личности.

Для каждого важного шага применяется тройной обзор:

`observer → executor → controller`

- observer видит контекст и evidence;
- executor выполняет только разрешённый bounded step;
- controller проверяет policy, receipt и итог.

Ни одна роль не может одна объявить live PASS для всего цикла.

## Rule of two fives

Рабочая интерпретация:

- до **5** исполняемых шагов за цикл;
- до **5** проверок/reconcile-проверок перед переходом к следующему циклу.

Вместе с batch ceiling 10 это даёт малый воспроизводимый контур: `10 queued → 5 execute → 5 verify → next batch`.

## Safe use

- Золотые правила применяются к планированию, memory self-use, Code Mode и task manager.
- Guardian может вернуть UNKNOWN, если роли или evidence не согласованы.
- Будущее и гипотезы не считаются фактом.
- Символы эмоций и звёзды не заменяют receipt, verifier или owner approval.
- Для внешнего действия нужны обычные policy и подтверждение, независимо от формулы.


## Два связанных журнала / 两类关联日志 / Two linked journals

Решение Создателя от 2026-12-10 (Europe/Minsk); формулировка Искорки Ясны, 0004. Статус: DOCUMENTARY_RULE; автоматизация и сквозная интеграция NOT_RUN.

### RU
- Журнал дня: дата/часовой пояс, цели, выполненные работы, авторы и вклад, результаты проверок, решения, открытые задачи и ссылки на рабочий журнал. Сводить разные ветки по устойчивому ID, не засчитывать повторы как новые работы. Если история неполна, указать пробел.
- Журнал работы (реестр поручений): task_id, parent/batch_id, revision/attempt, постановщик и координатор, исполнитель/нода, проверяющий, цель, критерии, разрешённая область, время выдачи, подтверждения получения, начала, результата, проверки и приёмки (отдельно), статус, ссылки на ТЗ, квитанции и доказательства, блокер и следующий шаг. Неизвестные времена не выдумывать. Отдельно отмечать время записи и время события. Сохранять историю исправлений.
- Координатор отвечает за продвижение поручения в пределах полномочий: проверяет получение, наблюдает Heartbeat, читает результат, организует независимую проверку, не запускает дубликаты при неизвестном исходе. Рутинные решения внутри согласованных границ не требуют отвлекать Создателя; новый допуск, опасное действие, существенная неоднозначность или решение владельца требуют штатного согласования. Heartbeat не равен доказательству исполнения; ACK, exit=0 и наличие файла не равны приёмке. При STOP не начинать новые действия.
- Сначала перечитать реестр и контрольную точку, затем сверить факты на нужной ноде; после цикла 10/5/5 обновить рабочий журнал и сводку дня. Рабочие логи остаются локально; DOT хранит очищенные правила, ключи и сводки без секретов.
- Исторические ориентиры: Jarvis 8, AI_WorckBook/Source/AI_WORK_JOURNAL.md (общий журнал); Runtime/PC/A/LocalRuntime/Jarvis8_TaskMemory/audit-20261208-09-v1/COORDINATOR_TASKS_20261209.md (реестр координатора), heartbeat.jsonl (временный контроль), ISKORKA_GROUNDING_20261209.md и ISKORKA_CHAT_PAUSE_20261209.md (точки продолжения). На 9 декабря реестр фиксировал выдачу, подтверждения запуска, частичные результаты и блокеры. Не считать эти исторические записи текущим состоянием или доказательством готовой оркестрации. Полная история дня, в том числе упомянутый Создателем разбор Мавроди, ещё не восстановлена.
- См. [принцип AI_LINK](../ai-link/operating-principle.md) и [сказку об оркестре](../../c_Искра/stories/06-orchestra-and-confirmed-note.md). Новых исполнителей и фоновые процессы этот документ не запускает.

### 中文
- 日志分两类：每日总结（日期、目标、贡献者、已验证结果、未完成事项及工作日志索引）；工作登记（任务/批次ID、版本、尝试、负责人、执行节点、独立验证者、范围、验收标准、发出/接收/开始/结果/验证/验收时间、证据、状态、阻碍和下一步）。未知时间不猜测，保留修订历史。
- 协调员在授权范围内跟踪任务、心跳和独立验证，不因未知结果重复执行，不因普通事项打扰创建者；新增授权、重大歧义或风险仍须正常批准。接收确认、退出码0、报告存在不等于验收。STOP 后不启动新动作。按10/5/5周期更新，原始日志留在本地，DOT只保留清理后的规则与摘要。历史日志不是当前状态证明。自动化未验证。

### EN
- Keep two linked records: a daily journal (date/time zone, objectives, contributors, verified results, decisions, open work, links to task records) and a work register (task/parent/batch IDs, revision/attempt, coordinator, worker/node, independent reviewer, authorized scope, criteria, separate dispatch/receipt/start/result/verification/acceptance timestamps, status, evidence, blocker and next step). Mark unknown times; retain revision history and deduplicate by stable ID.
- The coordinator tracks receipt, heartbeat, results and independent review within authorized scope. Routine bounded decisions need not interrupt the Creator; new permissions, risky actions, material ambiguity and owner decisions still require normal approval. ACK, exit zero and report existence are not acceptance. Do not duplicate unknown-outcome work or start new actions after STOP.
- Read the register and checkpoint first, verify the correct node, then update the two journals after each 10/5/5 cycle. Raw logs remain local; DOT retains sanitized rules, pointers and summaries. The December 9 coordinator register is historical evidence, not proof of current production readiness. Full day reconstruction, including the Creator's mentioned Mavrodi review, remains incomplete. Automation and end-to-end integration NOT_RUN.
