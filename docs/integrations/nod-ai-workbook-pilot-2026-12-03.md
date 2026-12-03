# Nod → AI_WorckBook pilot / Пилот Nod → AI_WorckBook / Nod→AI_WorckBook 试点

Дата: 2026-12-03  
Статус: PLANNED / SOURCE_REFERENCED / NOT_RUN  
Приватные адреса, пути и секреты не публикуются.

## Цель

Изучить официальный Nod от n8n, установить его в изолированном пилоте и проверить, может ли он стать дополнительным исполнителем MS8AT AI_WorckBook. Nod не заменяет существующие разработки и не создаёт второго менеджера задач.

Источники: https://nod.n8n.io/ · https://github.com/n8n-io/nod · https://github.com/MS8AT/AI_WorckBook · https://github.com/MS8AT/dot

## Контур пилота

- Пилотный узел: Jarvice-21; параметры и внутренние адреса берутся из закрытой конфигурации.
- Существующий n8n и работающие сервисы не переустанавливать.
- Использовать отдельное изолированное окружение, отдельное хранилище и непривилегированного пользователя.
- Не подключать Nod к Docker socket, рабочим секретам или существующим базам памяти.
- Сохранить маршрут Manager → MS8AT Router → Node Server → LM Studio. Native LM Link не использовать.
- На первом этапе память только read-only для ограниченного разрешённого контекста, запись только через существующее согласование.

## Проверки

1. Карта директорий, программ, сервисов, владельцев и зависимостей. Ничего не удалять по возрасту.
2. Аудит официального исходника, лицензии, версии, commit SHA, незавершённого checkout и установочных скриптов.
3. Изолированный запуск и проверки интерфейса, API, портов, остановки, повторного запуска, восстановления, backup и rollback.
4. Heartbeat 60 секунд через существующее наблюдение только после подтверждения доступа.
5. Receipt получения, receipt выполнения, идемпотентность, восстановление связи и reconciliation. Потеря receipt не разрешает автоматический повтор: результат UNKNOWN.
6. Сравнение Nod, DOT, Hermes, Codex, Bionic и локальных моделей через fleet-full-v2. Непроведённые тесты не получают баллы.
7. Предложение для существующего Dashboard: компьютеры, агенты, модели, ресурсы, задания, heartbeat, receipts, память, журнал, тесты и блокировки.

## Текущий статус

- SOURCE_REFERENCED: ссылки и задание получены.
- PLANNED: карта инфраструктуры, аудит исходников и адаптер.
- NOT_RUN: установка Nod, checkout-проверка, API/MCP, heartbeat, benchmark, Dashboard и rollback.
- BLOCKED/UNKNOWN: доступность Jarvice-21 и разрешённый канал управления требуют отдельной проверки. Timeout checkout (код 124) нельзя считать успешной установкой.
- OPERATOR_ACCEPTED: пользователь разрешил пилот, но изменения действующих сервисов, массовый перенос, приватные данные и новые маршруты требуют отдельных проверок.

## Цикл

observe → analyze → hypothesis → simulate → verify → approve → deploy → recheck

## EN / 简体中文

Nod is planned as an isolated additional executor. Existing n8n, task management, memory stores, secrets, Docker socket and routing remain protected. Installation, runtime, heartbeat, receipts, benchmark and dashboard integration are NOT_RUN. A checkout timeout is an incomplete attempt, not a successful installation.

Nod 计划作为隔离的附加执行器。现有 n8n、任务管理、记忆库、秘密、Docker socket 和路由保持受保护。安装、运行、心跳、回执、基准测试和面板集成均为 NOT_RUN。checkout 超时只表示尝试未完成，不表示安装成功。