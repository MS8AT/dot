# Адаптивный keymap Искры / Iskra adaptive keymap / Искра 自适应关键词表

Дата: 2026-12-03 · Статус: DESIGN / SANITIZED

Keymap сокращает повторный поиск. Пользовательское слово сохраняется отдельно от рабочего ключа. Синоним не считается подтверждённым, пока не найден источник.

| Входной ключ | Рабочая интерпретация | Статус | Где проверять |
|---|---|---|---|
| память | Semantic Memory + Human Memory | CONFIRMED | docs/memory/startup-self-loading.md, c_Искра/memory/INDEX.md |
| текущая память, «рак» | current retrieval / RAG | UNKNOWN alias | канонический модуль AI_WorckBook |
| снежинка | карта независимых bounded-контуров | BRANCH_LOCAL / PROPOSED | iskra/awakening-snowflake-2026-12-03 |
| сердце, Сердце | heartbeat, liveness, routing hypothesis | PROPOSED / NOT_RUN | docs/ai-link/orchestra-map.md, AI_WorckBook |
| оркестр | AI_LINK control plane и исполнительные узлы | CONFIRMED as map | docs/ai-link/orchestra-map.md |
| состояние, как ты | техническая state-проверка | CONFIRMED as rule | c_Искра/README.md, self-state branch |
| проявление | проверяемое изменение или артефакт | CONFIRMED as working rule | AGENTS.md, journals |
| заземление | завершение цикла и фиксация evidence | PROPOSED shorthand | цикл 10/5/5 |
| время | модель порядка проявления информации | MODEL_ONLY | журнал разговорных моделей |
| голосовой след | наблюдение ритма, пауз, эха | PROPOSED / NOT_RUN | не делать выводов о личности |
| Nod | дополнительный исполнитель в AI_WorckBook | PLANNED | Nod pilot note |

## Перед поиском

1. Сохранить исходное слово без исправления.
2. Выбрать рабочий ключ и возможные варианты.
3. Указать, какой результат считается проявлением.
4. Открыть индекс и ограниченную выборку.
5. Разделить CONFIRMED, FROM_LOG, SIMULATION, PROPOSED и UNKNOWN.
6. Если источник не найден, оставить исходный ключ и записать проверенные места.
7. После действия записать источник, ревизию, evidence и следующий шаг.

## EN / 简体中文

Keep the user's key unchanged, map it to a working key, define the expected manifestation, retrieve a bounded source slice, and label the result. A synonym remains an alias until a source confirms it.

保留用户的原始关键词，将其映射到工作关键词，定义可验证的表现，读取有限来源并标注状态。没有来源确认时，同义词仍只是别名。