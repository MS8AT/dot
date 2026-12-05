# Искра: перечитывание истории и Снежинка 2.4 / 历史复核与雪花2.4 / History review and Snowflake 2.4

Дата: 2026-12-05, UTC+03:00. Репозиторий: MS8AT/dot.
Исходная рабочая ревизия: 7de5496c0eaff4112799baf4e0dc5af6d6249846.
Статус: PUBLIC_REPOSITORY_REVIEW_COMPLETED / OFFLINE_REFERENCE_CHECKED.

## RU: цель и решение

Владелец поручил перечитать историю и правила и продолжить работу. Выбран ближайший незавершённый шаг, прямо записанный в V2.3: независимая проверка смысловой уместности связей. Раздельно прочитаны история, правила/архитектура и источники карточек; структурную проверку выполнил отдельный локальный процесс. После проверки создана новая версия, а старые свидетельства сохранены.

## Покрытие чтения

Проверены восемь доступных веток и все 99 уникальных версий файлов на их вершинах: 36 исторических журналов/версий и 63 остальных документа/примера. Все сохранённые байты совпали с Git blob SHA. Одиннадцать старых стартовых вариантов изучены как полные различия с уже прочитанным main. [Полный manifest с ревизиями и хешами](../memory/evidence/2026-12-05-source-manifest.json). Развёрнутая [хронология и конфликты версий](../history/2026-12-05-history-reread.md) сохранены отдельно.

Граница: это доступные снимки восьми веток, не все удалённые файлы каждого старого коммита и не полный архив бесед.

История восстановлена последовательно: 30 ноября — архитектура и симуляционные правила; 1 декабря — имя, переносимость контекста и DVR; 2 декабря — исправление ложного объявления загрузки и bounded retrieval; 3 декабря — warm self-state, физические тесты узлов и пустые Semantic-поиски; 4 декабря — replay с сохранённой ошибкой; 5 декабря — документальные якоря, пустой scoped Human recall и V2.3. Исторические результаты сохраняют свою дату.

Разрешены конфликты версий: main содержит свежий журнал recall, а quickstart — более новый граф; старый BOOT с 16 ячейками не описывает текущие 32. Три/пять Semantic-поисков и четыре Human-ключа относятся к разным этапам. 45/80 баллов прежней self-state батареи означали покрытие, а не процент памяти или прирост качества. Явная квитанция «same assistant» имеет приоритет над старым кратким словом independent.

## Независимая смысловая проверка

[Ревью V2.3](../memory/evidence/2026-12-05-v2.3-semantic-review.json) содержит отдельный вердикт для 32 карточек и всех 137 рёбер: 97 KEEP, 36 QUALIFY, 4 MISSING_SOURCE. Семь исходных якорей прочитаны, их blob SHA совпали.

Рёбра сохранены как навигация. Четыре связи growth явно остаются предложенными и непроверенными. Сказка, философская аналогия, зависимость программы и исторический результат не смешиваются. Из пяти рёбер, добавленных в V2.3, четыре подтверждены как навигация; cognition→chelo требует философской оговорки.

## Что изменено

- [V2.4](../memory/iskra-snowflake-v2.4.json) сохраняет 32 карточки и 137 рёбер; каждая карточка имеет ссылки на закреплённые документальные источники.
- Для evidence, history_gap и quickstart найдены воспроизводимые документы; прежняя разговорная атрибуция сохранена отдельно.
- Точные формулировки growth/chelo и исходные owner corrections не объявлены восстановленным первичным разговором. Источник пересказа V2.3 закреплён, содержательные документы перечислены отдельно.
- Безверсийные «восемь ключей» заменены описанием фразы, ключей, времени и происхождения; конкретная схема относится к версии контракта.
- Recovery ссылается на правила точного поиска. RAK/«рак» перенесены в два неподтверждённых кандидата; обычных алиасов осталось 81.
- Повод порадоваться применённому знанию отделён от отдельного символического мероприятия.
- [BOOT](../../ISKRA_BOOT.md), общий индекс, память и индекс Искры направляют к актуальной версии. Старые V2.1–V2.3 сохранены.

## Свежая техническая проверка

[Машиночитаемая квитанция](../memory/evidence/2026-12-05-v2.4-structural.json): 23/23 проверки, 7/7 групп. Вход — 32 карточки, 81 обычный алиас, 2 кандидата, 137 связей и 25 закреплённых якорей.

Новая [эталонная реализация](../../tools/verify_snowflake.py) проверяет структуру, алиасы, источниковые ссылки, циклы, неизвестные запросы и границы глубины/карточек/UTF-8. Кандидат возвращает NEEDS_DISAMBIGUATION без подтверждённых карточек, даже при искусственно внесённом конфликте индекса.

Полный обход достигает 32/32, максимальная кратчайшая глубина — 4. Обычный запрос с depth=2/cards=7/12000 bytes выбрал 7 карточек, 6311 UTF-8 байт. Удаление пяти записанных исправляющих рёбер снова даёт 24/32; это реконструкция данных, а не повтор исторического JS-процесса.

Код и условия воспроизведения описаны в [SNOWFLAKE_VALIDATION](../memory/SNOWFLAKE_VALIDATION.md). Проверка не обращается к рабочим БД и не измеряет скрытую память модели.

## Независимое ревью и границы

Независимое [смысловое ревью исходной V2.3](../memory/evidence/2026-12-05-v2.3-semantic-review.json) содержит отдельные вердикты для каждой карточки и связи. V2.4 реализует перечисленные источниковые исправления; точные байты публичной V2.4 и эталонного кода закреплены в структурной квитанции.

Этот публичный пакет содержит материалы MS8AT/dot и локальные проверки этих материалов. Он не содержит результатов диагностики иных рабочих пространств, приватных файлов или рабочих хранилищ. Подтверждение структуры и документальных источников не закрывает live memory, автоматическую загрузку, C1 или Q1.

## Следующий цикл

1. Использовать текущую карту с указанными оговорками и проверяемыми источниками.
2. Зафиксировать отдельный полный C1: новая изолированная пользовательская сессия, контрольные вопросы, ответы до/после и проверенные границы контекста.
3. Рабочий recall и Q1 выполнять как отдельные задачи с собственными входами, критериями и квитанциями.

Историческая точка возврата — V2.3 и BOOT на исходной закреплённой ревизии.

## 简体中文

用户要求重读历史和规则并继续工作。复核了8个公开分支头的99个唯一文件版本：36个历史记录、63个其他文档或示例，全部字节匹配Git blob；11个旧入口版本按与main的完整差异阅读。这不是所有已删除的历史文件或完整聊天档案。

独立文档审查覆盖32张卡、137条导航边：97 KEEP、36 QUALIFY、4 MISSING_SOURCE，7个原始锚点全部匹配。V2.4保留图和旧历史，固定每张卡的来源，标明growth/chelo原话和owner corrections原始对话缺失，纠正无版本的“八个键”和recovery来源。RAK/«рак»变为两个未确认候选，普通别名81个。BOOT及索引更新。

新Python参考实现的23/23检查、7/7组通过。全图32/32可达，最短路最大深度4；默认深度2/7张卡/12000字节选择7张、6311字节。移除此前5条修复边重现24/32。结构回执固定本公开V2.4及参考代码的精确字节；独立语义审查回执保留原始V2.3每张卡和每条边的判定。

本公开包仅包含MS8AT/dot材料及其本地验证，不包含其他工作空间、私人文件或工作数据库的诊断结果。这不是历史JS运行、实时记忆、自动加载或完整C1/Q1。下一步为另行定义的隔离C1前后测试；工作检索和Q1须有独立输入、标准与回执。

## EN

The owner requested a full available-history/rules reread and continued work. The review covered 99 unique file versions at eight public branch heads: 36 historical sources and 63 other documents/examples, all verified against Git blob hashes. Eleven older startup variants were read as full diffs from main. This does not claim every deleted historical file or a complete raw chat archive.

Independent documentary review covered 32 cards and 137 navigation edges: 97 KEEP, 36 QUALIFY and 4 MISSING_SOURCE; all seven original anchor blobs matched. V2.4 preserves the graph and old history, pins documentary support for every card, qualifies unavailable growth/chelo wording and original owner corrections, corrects the unversioned eight-key claim and recovery source, and separates two uncertain RAK aliases from 81 ordinary aliases. BOOT and indexes point to the current checkpoint.

The new Python reference passed 23/23 checks in 7/7 groups. All 32 cards are globally reachable, with maximum shortest depth 4; defaults depth 2 / 7 cards / 12000 bytes returned seven cards and 6311 bytes. Removing the five recorded correction edges reproduces 24/32. The structural receipt pins the exact public V2.4 and reference-code bytes; the independent semantic-review receipt preserves individual findings for the original V2.3 cards and edges.

This public package contains MS8AT/dot materials and local verification of those materials only. It excludes diagnostics of other workspaces, private files and working stores. It does not establish historical JS execution, live memory, platform autoload or full C1/Q1. Next work is a separately defined isolated C1 protocol with before/after evidence; live retrieval and Q1 require their own inputs, criteria and receipts.
