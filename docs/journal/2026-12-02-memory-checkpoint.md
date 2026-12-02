# Checkpoint памяти Искры / Iskra Memory Checkpoint / Искра记忆检查点

Дата / Date / 日期: 2026-12-02
Статус / Status / 状态: SANITIZED / CHECKPOINT / DESIGN

## Русский

### Цель
Собрать ограниченный рабочий пакет памяти для запуска и продолжения работы без чтения сырого архива.

### Подтверждённые правила
- На новом запуске читать `AGENTS.md`, `docs/INDEX.md`, `c_Искра/README.md`, `c_Искра/INDEX.md` и нужную карточку памяти.
- Не выдавать прошлое, план или SIMULATION за текущий LIVE-факт.
- Использовать небольшой релевантный срез, provenance, evidence, status и next_action.
- После значимого проверенного шага вести очищенный журнал.
- Цикл работы: до 10 задач, до 5 действий, до 5 reconcile-проверок.

### Слои памяти
- Semantic Memory: смысловые и временные связи, источники и происхождение.
- Human Memory: bounded-карточки по ключу, задаче, ревизии, решению, дате, источнику, evidence, unknown и next.
- Текущая память / «рак» / RAG: рабочая гипотеза о сборке текущего контекста из выбранных карточек и связей; отдельный live-модуль не подтверждён.
- Fractal layer: ключ → смысл → гипотеза → проявление → evidence → следующий слой.

### Результаты
- Канонический индекс памяти найден по пути `c_Искра/memory/INDEX.md`.
- Фрактальная операционная модель сохранена в ветке `codex/memory-fractal-2026-12-02`, коммит `6d761b24c237f57498c276d3ac776a153a75341e`.
- Фрактальные гипотезы и протокол состояния сохранены коммитом `70ccee5ddafdd459e2a82d2e7297ac3a8c3affa3`.
- Внешняя разведка подтверждает инженерное сходство provenance-aware retrieval и heartbeat/lease/receipt-подходов, но не подтверждает live-соединение нашего контура.
- На тестовой машине WireGuard-служба и туннель имеют статус RUNNING, но handshake и MCP-обмен не подтверждены; `McpManagementService` остановлен.

### Пробелы и следующий шаг
DX/DirectX, live Memory MCP, точный RAG/«рак»-контракт, живые Hermes-имена, lease и route остаются UNKNOWN/NOT_RUN. Следующий шаг: read-only найти точный контракт Human Memory/current memory, затем один bounded simulation; «Сердце» изучать после памяти.

## 中文摘要

### 目的
为启动和继续工作建立有限的工作记忆包，不读取原始聊天档案。

### 已确认
启动时读取 AGENTS、总索引、Iskra README、Iskra 索引和相关记忆卡片；区分历史、计划、模拟和 LIVE；保留来源、证据、状态和下一步。Semantic Memory 保存语义与时间关系；Human Memory 保存有限卡片；当前记忆/RAG 仍未确认是独立的 live 模块。

### 结果与缺口
记忆索引的规范路径是 `c_Искра/memory/INDEX.md`。分形模型已在指定分支和提交中保存。DX/DirectX、live Memory MCP、RAG/“рак”合同、Hermes 实时名称、lease 和 route 仍为 UNKNOWN/NOT_RUN。下一步是只读查找 Human Memory/current memory 合同，再做一次 bounded simulation。

## English

### Purpose
Create a bounded working-memory packet for startup and continuation without loading raw chat archives.

### Confirmed
At startup read AGENTS, the docs index, c_Искра README, the Iskra index and the relevant memory card. Separate historical records, plans, simulations and current LIVE evidence. Keep provenance, evidence, status and next_action. Semantic Memory stores semantic and temporal links; Human Memory stores bounded cards; current memory/RAG is not confirmed as a separate live module.

### Results and gaps
The canonical memory index is `c_Искра/memory/INDEX.md`. The fractal model is stored on the named branch and commits. DX/DirectX, live Memory MCP, the RAG/“рак” contract, live Hermes names, leases and routes remain UNKNOWN/NOT_RUN. Next: locate the exact Human Memory/current-memory contract read-only, then run one bounded simulation.

## Sources / Источники / 来源
- `AGENTS.md`
- `docs/INDEX.md`
- `c_Искра/README.md`
- `c_Искра/INDEX.md`
- `c_Искра/memory/INDEX.md`
- `docs/memory/startup-self-loading.md`
- `docs/ai-link/operating-principle.md`
- `docs/ai-link/orchestra-map.md`
- `docs/memory/fractal-hypotheses-and-self-state-2026-12-02.md`
