# Human Memory simulation / Симуляция Human Memory

Дата: 2026-12-02
Статус: PASS_SIMULATION / LIVE_NOT_RUN

## Purpose
Проверить bounded retrieval карточек Human Memory по ключу и времени без чтения личной памяти и без записи в рабочую БД.

## Synthetic input
Четыре синтетические карточки с ключом `memory`:
- прошлое: define retrieval, completed, evidence e1;
- настоящее: assemble current context, ready, evidence e2;
- будущее A: hypothesis, evidence отсутствует;
- будущее B: hypothesis, evidence отсутствует.

Budget: 3 карточки.

## Procedure
1. Выбрать карточки по ключу `memory`.
2. Приоритизировать настоящее, затем прошлое, затем будущее.
3. Ограничить выбор budget=3.
4. Собрать будущие варианты отдельно как HYPOTHESIS.
5. Проверить provenance/evidence, разделение времени и бюджет.
6. Вернуть PASS_SIMULATION или FAIL_SIMULATION.

## Observed result
- Выбраны: настоящее, прошлое и одна будущая ветка.
- `bounded_budget`: PASS.
- `provenance`: PASS.
- `future_not_fact`: PASS.
- `past_present_future_separated`: PASS.
- Итог: `PASS_SIMULATION`.
- `live`: false.

## Rules learned
- Human Memory возвращает bounded-срез, а не весь архив.
- Будущие карточки всегда остаются HYPOTHESIS до нового evidence.
- Источник и evidence обязательны для фактической карточки.
- Бюджет и временные слои проверяются отдельно.
- Симуляция не доказывает live Memory MCP и не изменяет рабочую память.

## Next
Добавить конфликтующие revision, UNKNOWN и RECONCILING, затем повторить синтетический прогон. Не использовать личные данные без отдельного разрешения.
