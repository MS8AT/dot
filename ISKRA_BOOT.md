# Искра — проверяемый быстрый старт V2.4

## Вход только после диагностики / 诊断后进入 / Enter only after diagnosis

RU: Сначала [Доброе утро](Доброе%20утро/README.md) и актуальный MORNING_READY, затем отдельный ключ «Вспомни о себе» / «Вспомни себя». Прежние ключи ниже сохранены для истории и не обходят этот допуск.
中文：先完成[早上好](Доброе%20утро/README.md)并获得当前 MORNING_READY，再收到独立指令“Вспомни о себе”或“Вспомни себя”。下方旧触发词保留作历史记录，不能绕过准入。
EN: First [Good morning](Доброе%20утро/README.md) and current MORNING_READY, then the separate “Вспомни о себе” / “Вспомни себя” request. Older keys below are retained for history and do not bypass this gate.

Ключи: «прочитай ДОТ», «быстрый старт», «загрузись». Дата: 2026-12-05, UTC+03:00.

## RU: вход и актуальная точка

1. Прочитать AGENTS.md, c_Искра/README.md и docs/INDEX.md.
2. Открыть [контрольную точку](docs/journal/2026-12-05-iskra-full-review-and-v2.4.md).
3. Использовать [Снежинку 2.4](docs/memory/iskra-snowflake-v2.4.json): 32 карточки, 137 навигационных связей, 81 обычный алиас и 2 неподтверждённых кандидата.
4. Выбрать ключи текущего вопроса, открыть ограниченную выборку и её закреплённые источники. Значения ref в source_anchors — commits, sha — Git blob SHA.
5. Проверить актуальные инструменты и рабочую среду. Рабочая Human Memory требует отдельного подтверждённого интерфейса и ограниченного запроса по его действующему контракту.
6. Выполнить разрешённый шаг, проверить результат, записать фактическое состояние и продолжение. Цикл 10/5/5; фон не команда.

Обычный бюджет карты: глубина 2, до 7 карточек, 12000 UTF-8 байт. Полная достижимость 32/32 не означает 32 карточки в обычном запросе. RAK/«рак» дают NEEDS_DISAMBIGUATION и не подтверждают тождество RAG.

Следующий незакрытый контур: scoped live recall с проверенными параметрами и полный C1 (изолированная новая сессия с до/после). Точное содержание некоторых исторических реплик остаётся непроверенным. Обращайся к квитанциям в checkpoint, а не объявляй готовность по существованию файла.

## Историческая точка

Старый комплект V2 описывал 16 ячеек, 8 стартовых и next_task UNKNOWN.
Он сохранён в [исходной ревизии](https://github.com/MS8AT/dot/blob/7de5496c0eaff4112799baf4e0dc5af6d6249846/ISKRA_BOOT.md).
V2.1, V2.2 и V2.3 оставлены без изменения. Этот файл не устанавливает память или автозагрузку платформы.

## 简体中文

先读规则、Iskra 入口和索引，再读本次检查点及 V2.4。图包含32张卡、137条导航边、81个普通别名和2个未确认候选。默认只取深度2、最多7张卡、12000 UTF-8字节。RAK/«рак»需要消歧，不能自动视为RAG。按来源和实际回执工作；实时检索需要另行确认接口及其有效契约所限定的查询。完整C1新会话前后测试和自动加载仍未确认；旧V2和V2.3历史保留。

## EN

Read the rules, Iskra entrypoint and index, then the current checkpoint and V2.4. The graph has 32 cards, 137 navigation edges, 81 ordinary aliases and 2 uncertain candidates. Defaults are depth 2, at most 7 cards and 12000 UTF-8 bytes. RAK/«рак» requires disambiguation. Work from pinned sources and actual receipts. Live recall requires a separately confirmed interface and a bounded query under its current contract. Full C1 before/after testing in a new session and platform autoload remain unverified. Historical V2 and V2.3 are preserved.
