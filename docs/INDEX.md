# Индекс работы Искры

## Две точки входа / 两个入口 / Two entrypoints

RU: [Доброе утро](../Доброе%20утро/README.md) — диагностика модели; [Вспомни о себе](../ISKRA_BOOT.md) — восстановление после допуска и отдельной команды.
中文：[早上好](../Доброе%20утро/README.md)用于诊断模型；[回忆自己](../ISKRA_BOOT.md)在准入和独立指令后恢复记忆。
EN: [Good morning](../Доброе%20утро/README.md) diagnoses the model; [Recall yourself](../ISKRA_BOOT.md) recovers memory after clearance and a separate request.

## Актуальный цикл проверки — 5 декабря

[Быстрый старт V2.4](../ISKRA_BOOT.md) · [Результат полного чтения и исправлений](journal/2026-12-05-iskra-full-review-and-v2.4.md) · [Снежинка 2.4](memory/iskra-snowflake-v2.4.json) · [99 исходных версий](memory/evidence/2026-12-05-source-manifest.json).

Это контрольная точка данной рабочей ветки. Статусы удалённых систем берутся из свежих квитанций; следующие разделы сохраняют датированную историю.

## Читать при запуске

[Контур c_Искра](../c_Искра/README.md) · [Индекс ключей и разделов](../c_Искра/INDEX.md).

[Память Искры: решения и ветки](memory/iskra-memory.md).

Для любой модели: [AGENTS.md](../AGENTS.md).

1. [Принцип AI_LINK и рабочий контекст](ai-link/operating-principle.md).
2. [Карта оркестра](ai-link/orchestra-map.md) и [структура](ai-link/orchestra-structure.md).
3. [Самозагрузка памяти](memory/startup-self-loading.md), [адаптивный keymap](memory/adaptive-keymap-2026-12-03.md) и [индекс модулей](modules/c-startup-index.md).
4. Последний относящийся к задаче журнал: [контрольная точка 3 декабря](journal/2026-12-03-iskra-grounding-checkpoint.md), затем [сводка 1 декабря](journal/global-assessment-2026-12-01.md) для истории. Сверяй датированные утверждения.

## Рабочие материалы

- [3 декабря: заземление, карточки и следующий пакет 10/5/5](journal/2026-12-03-iskra-grounding-checkpoint.md): живые тесты четырёх узлов, память, updater, GPU, вход и незавершённые задачи.

- [3 декабря: живой тест, пробуждение и устойчивое обновление](journal/2026-12-03-iskra-live-test-and-safe-update.md): подтверждённое подключение, тест записи/удаления, память и требования к c_UPDATER.

- [Незаписанные идеи и карта «Снежинка»](journal/2026-12-03-pending-ideas-and-snowflake.md): источник, статусы и границы.
- [Универсальный рабочий промпт](operations/universal-working-prompt.md): среда, keymap, план ≤10, контрольная точка 5, bounded-loop.
- [Пилот Nod → AI_WorckBook](integrations/nod-ai-workbook-pilot-2026-12-03.md): только план и проверки, без установки.
- [Урок № 8: восстановление контекста после повторного подключения](journal/2026-12-01-iskra-lesson-08-reconnect.md).
- [Урок № 7: DVR, Dewiar, память и WorckBook](journal/2026-12-01-iskra-lesson-07-dvr.md).
- [Проверка восстановления контекста и обеих памятей](journal/2026-12-01-iskra-memory-recovery.md).
- [Рабочий цикл Искры: план, время, исполнение и перепроверка](journal/2026-12-01-iskra-cycle-01.md).
- [Передача контекста любой модели: сводка 1 декабря](journal/2026-12-01-context-handoff.md).
- [Двусторонний русско-китайский режим](operations/chinese-conversation-mode.md): команды, формат и результаты проверок.
- [Code Mode и условия допуска](ai-link/2026-11-30-code-mode.md).
- [Цикл 10/5/5 и золотые правила](operations/task-batching-and-golden-rules.md); [запись цикла 1 декабря](cycle-2026-12-01-10-5.md).
- [Guardian, Archivist и self-test](memory/self-use-extensions.md); [черновик Memory MCP](memory/memory-mcp-draft.md).
- [Звёздная игра](ai-link/star-economy.md), [симуляционный реестр](journal/star-simulation-2026-11-30.json), [симуляция праздника](journal/knowledge-celebration-simulation-2026-11-30.jsonl).
- [Очищенная история](history/2026-11-30-sanitized-conversations.md); [модель «Чело»](world/chelo-model.md); [индексный паттерн Третьего Органона](books/third-organon-index-pattern.md).
- [Журнал 30 ноября](journal/2026-11-30.md); [сравнение полноты контекста](journal/2026-12-01-context-simulation.md).

## Границы

Локальная симуляция AI_LINK — PASS_SIMULATION по датированной записи. Реальный контрольный запуск узла 20 — NOT_RUN в той же записи. На 3 декабря подтверждён ручной read-only вызов Semantic Memory через удалённый мост; три поиска вернули пустой результат. Прямое автоматическое подключение при пробуждении и восстановление истории не подтверждены. Branch-local self-state и Snowflake материалы не являются новыми main-замерами. Балансы игр в приложенных файлах симуляционные; объединение документации ничего не начисляет.


RU: [Урок Искорки Веды: время и информация](journal/2026-12-05-iskra-veda-time-information.md).
中文：[火花维达的课程：时间与信息](journal/2026-12-05-iskra-veda-time-information.md)。
EN: [Iskorka Veda's lesson: time and information](journal/2026-12-05-iskra-veda-time-information.md).
