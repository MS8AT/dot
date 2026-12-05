# Проверка Снежинки / Snowflake validation / 雪花验证

## RU

V2.4 — уточнённая документальная карта. Исходная V2.3 сохранена. Все 137 рёбер остаются навигацией: 97 получили KEEP, 36 QUALIFY, 4 MISSING_SOURCE в независимом документальном ревью V2.3. Четыре связи growth остаются предложенными и непроверенными. Сказки, философские аналогии, рабочие правила и датированные результаты имеют разные статусы.

В карточках semantic_review.status сохраняет исходную находку V2.3; resolution и текущий статус карточки описывают её обработку в V2.4. Ограничения каждого ребра находятся в связанном ревью и остаются частью контекста.

Для воспроизведения из корня репозитория:

~~~sh
python3 -I tools/verify_snowflake.py docs/memory/iskra-snowflake-v2.4.json --output /tmp/iskra-v2.4-check.json
~~~

Проверка читает JSON и записывает только указанный отчёт. Новая эталонная реализация выполняет BFS с удалением повторов при добавлении в очередь. Глубина 0 означает только корневую карточку; 0 карточек или 0 байт — пустой результат. Бюджет измеряется по каноническому UTF-8 JSON-массиву карточек, а не по токенам модели. При первом превышении байтового бюджета обход останавливается.

Точный нормализованный кандидат RAK/«рак» возвращает NEEDS_DISAMBIGUATION с предложенным target и без подтверждённых карточек. Неизвестный ключ возвращает UNKNOWN. Полная достижимость графа и ограниченный recall проверяются отдельно.

Код является новой открытой эталонной реализацией. Он не восстанавливает прежний незаархивированный JS runtime и не обращается к рабочим Semantic/Human Memory. Проверка нового helper-контекста, если её квитанция присутствует, не равна новому чату ChatGPT, автоматической загрузке или полной батарее C1/Q1.

Для отката вернуться к закреплённой V2.3 и её старому BOOT. Исходные исторические журналы не переписаны.

## 简体中文

V2.4是有来源限定的文档导航图。独立复核V2.3的137条边：97保留、36需限定、4缺原始来源；growth相关边仍属未验证提案。运行上面的Python命令可重现结构及新参考遍历。它使用BFS、入队去重和明确的深度/卡片/UTF-8字节预算；候选别名需要消歧。此代码不调用工作记忆库，也不证明平台自动加载或完整C1/Q1测试。旧V2.3及历史记录保留以便回退。

## EN

V2.4 is a source-qualified documentary navigation graph. Independent V2.3 review classified 137 edges as 97 KEEP, 36 QUALIFY and 4 MISSING_SOURCE; growth links remain unverified proposals. The command above reproduces structural checks and a new BFS reference traversal with enqueue deduplication and explicit depth/card/UTF-8 budgets. Candidate aliases require disambiguation. This code does not call production memory or establish platform autoload or full C1/Q1 acceptance. V2.3 and historical records remain available for rollback.
