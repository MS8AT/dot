# Третий Органон: индексный паттерн

Статус: CHECKED_NOW / FROM_LOG.  
Источник на JARVICE-20: `/raid/AI/share/WORK/AI_WorckBook/Source/BOOK`.  
Файл: `original/07_third_organon_2026-08-28.pdf`.  
Идентификация: «Третий Органон (версия от 28.08.2026)», 1159 страниц, SHA-256 зафиксирован в локальном BOOK_INDEX и original_manifest. Это и есть наиболее вероятная книга, которую Создатель называл «третьей Aragon/Архонт»; точное пользовательское произношение остаётся UNVERIFIED.

## Что реально найдено

- `BOOK_INDEX_AI.md` содержит карточку книги и 102 раздела/якоря.
- `AI_BOOK/evidence/book_structure_summary.json`: 7 книг, 339 TOC entries, 36 страниц evidence оглавлений, semantic cards enriched.
- `BOOK_INDEX_README_RU.md`: для третьего органона индексируются 172 библиографические записи.
- Распознанный слой находится в `AI_BOOK/corpus/` и `AI_BOOK/evidence/`, а оригиналы — в `original/`.

Полный текст книги в публичный GitHub не копируется. Здесь сохранён только безопасный метод индексации и ссылки на локальный source/path.

## Индексный паттерн, пригодный для C_* startup

1. **Collection index**: список книг/источников с `book_id`, author, source path, pages, SHA и status.
2. **Hierarchy**: книга → раздел/глава → anchor → страницы → semantic card.
3. **Evidence**: для каждого якоря хранить `body_pdf_page`, `page_end`, `body_match_status`, `source`.
4. **Semantic layer**: отдельный `semantic_index` связывает тему, intent, relation и временной контекст; similarity не является доказательством.
5. **Cross-links**: библиография, related keys, cards и generated views ссылаются на устойчивый `book_id`/anchor.
6. **Validation**: проверять совпадение якоря с body, границы страниц, digest и отсутствие непроверенных внешних загрузок.
7. **Bounded startup**: при старте читать collection index и нужные anchors, а не весь корпус.
8. **Provenance**: каждый вывод связывать с source path, revision, page/anchor, digest и status.

## Сопоставление с AI_LINK

| Паттерн книги | C_* startup |
|---|---|
| collection/book_id | module family/module_id |
| chapter/anchor | capability/tool key |
| page evidence | receipt/evidence_ref |
| semantic index | Semantic Memory query |
| card | Human Memory card |
| bibliography/source | provenance/source path |
| validation receipt | Guardian/Verifier result |
| appendices/tools | optional modules and derived views |

## Ограничения

Это извлечение структуры, а не утверждение, что вся книга прочитана dot. Содержание и цитирование требуют отдельного bounded чтения по конкретному anchor. Книга является интеллектуальным источником/методологическим материалом; её идеи не считаются автоматически научными фактами.
