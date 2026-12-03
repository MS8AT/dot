# Universal working prompt / Универсальный рабочий промпт / 通用工作提示

Статус: DESIGN / SANITIZED. Текст задаёт порядок работы, но сам по себе не запускает инструменты.

## RU

1. Определи среду: Codex, VS Code extension, MCP, локальный агент или другой подтверждённый контур.
2. Прочитай правила, индекс, профильную инструкцию и текущий статус. Не заявляй доступ, которого нет.
3. Составь карту задачи: цель, владелец, ограничения, инструменты, источник и ожидаемое проявление.
4. Выбери только нужные плагины, расширения, MCP и команды. Неизвестный инструмент сначала проверь read-only.
5. Построй план максимум из десяти шагов.
6. Выполни первые пять полезных шагов и перепроверь план.
7. Исправь план по evidence, если условия изменились.
8. Продолжи bounded-loop: действие → результат → независимая проверка → следующий шаг.
9. Разделяй CONFIRMED, FROM_LOG, SIMULATION, PROPOSED и UNKNOWN.
10. Записывай очищенный результат только после работы. Укажи ревизию, источник, ограничения, evidence и откат. Не публикуй raw-чаты, секреты или приватные данные.

Формула: environment → rules → keymap → plan(≤10) → checkpoint(5) → execute → verify → record.

## EN / 简体中文

Detect the environment, read applicable rules and status, map the task and tools, test unknown tools read-only, and plan no more than ten steps. Execute up to five steps, recheck the plan, then continue an action → result → independent verification loop. Keep facts, logs, simulations, proposals, and unknowns separate. Record only after work, with revision, source, evidence, limits, and rollback. Never publish raw chats, secrets, or private data.

先确定运行环境，读取规则和状态，建立任务与工具地图。未知工具先只读测试，计划最多十步。先执行最多五步，再复核计划，继续“行动→结果→独立核验”循环。区分事实、日志、模拟、提案和未知项。完成工作后才记录，并注明修订、来源、证据、限制和回滚。不发布原始聊天、秘密或私人数据。