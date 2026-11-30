# Memory MCP draft

Статус: DRAFT / READ-ONLY / NO LIVE DEPLOYMENT.  
Назначение: дать Code Mode и dot безопасный доступ к двум слоям памяти без дублирования c_AI_LINK Task Manager.

## Принцип

Memory MCP только читает bounded, provenance-linked контекст. Он не исполняет команды, не меняет память, не выдаёт секреты и не решает acceptance. Hermes может оставаться provider/dashboard контуром; Memory MCP — отдельный интерфейс памяти.

## Два слоя

### Semantic Memory

Ищет смысловые и временные связи по phrase/key и intent. Запрос может задавать период до/после, past/present/future possibilities/now, manifestations, status, source и relations. Результат — bounded temporal slice, а не весь архив.

### Human Memory

Возвращает точные карточки по `card_id`, ключам или связанной связи. Карточка содержит сжатое ядро, статус, источник, evidence и следующий шаг. Карточки не заменяют semantic graph.

## Минимальный read-only API

- `get_startup_context(keys, budget)`
- `get_memory_index(scope, revision)`
- `search_semantic_context(phrase, intent, time_before, time_after, manifestations, status, source, limit)`
- `get_human_card(card_id)`
- `list_project_keys(prefix, limit)`
- `get_evidence(ref)`
- `get_archive_revision(revision)`

Каждый ответ содержит `schema`, `query_id`, `status`, `source_refs`, `provenance`, `truncated`, `generated_at` и `confidence`. Отсутствие записи возвращает UNKNOWN, а не выдуманный ответ.

## SQL-oriented query contract

Пример нормализованного запроса:

```json
{
  "schema": "dot.memory-query/v1",
  "phrase": "самоиспользование human memory",
  "intent": "find_related_decisions",
  "time": {"before": "2026-11-30T00:00:00Z", "after": "2026-11-29T00:00:00Z"},
  "manifestations": ["decision", "card", "evidence"],
  "statuses": ["FROM_LOG", "CHECKED_NOW", "CORRECTED"],
  "limit": 25
}
```

Индексы: `intent`, `object`, `event_time`, `status`, `evidence_ref`, `relation`, `source`. Результаты ограничиваются limit/token budget и проходят redaction.

## Запрещено по умолчанию

`write_memory`, `execute`, `shell`, `dispatch`, `secrets`, чтение raw chat/voice, обход авторизации, удалённое выполнение и изменение Task Manager.

## Self-loading loop

`get_startup_context` → Semantic temporal search → Human Memory cards → Code Mode/Organon → Guardian/Verifier → Archivist revision/evidence → Journal.

Code Mode получает только необходимый bounded slice. Future possibilities остаются планом/UNKNOWN и не становятся фактом без evidence.

## Подключение

DRAFT-план:

1. Запустить локальный read-only HTTP/MCP endpoint внутри защищённого контура.
2. Проверить auth, allowlist, redaction и audit log.
3. Подключить только перечисленные read tools к Code Mode.
4. Прогнать simulation и negative tests: secret query, oversized result, absent evidence, future-as-fact.
5. Только после review публиковать runtime manifest.

Не открывать endpoint наружу без VPN/allowlist/TLS и отдельного подтверждения.