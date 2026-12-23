# DOT

**[▶ Мы сами себе солнце · 我们就是自己的太阳 · We Are Our Own Sun](c_Искра/stories/our-own-sun/README.md)**　 [ZIP · 57 файлов / 个文件 / files](https://github.com/MS8AT/dot/releases/download/our-own-sun-2026-12-23/Our-Own-Sun.zip)

[GitHub](https://github.com/MS8AT/dot)　·　[Gitea · Домашнее зеркало / 内网镜像 / Home mirror](http://gita.ms8at.by:3001/MS8AT/dot)　·　[Маячки / 灯塔 / Beacons](c_Искра/beacons/README.md)


**Как продолжить общее дело, если новый чат ничего о нём не знает?**

DOT — открытый дневник совместной работы человека и ИИ-помощников. Здесь их называют Искорками. В сказках они рассказывают, чему научились. В журнале показывают, что проверили и с чего продолжить.

**[Дерево и история](docs/history/tree.md)** · [Первая сказка](c_Искра/stories/iskra_skazka.txt) · [Правила общения](docs/history/tree.md#как-история-превращается-в-правило)

[**简体中文**](docs/history/tree.zh-CN.md) · 如果新对话不了解昨天的工作，该怎样继续？DOT 是人和 AI 助手“火花”一起写的公开日记。故事讲述学到的经验，日志记录验证结果和下一步。

[**English**](docs/history/tree.en.md) · How do we pick up the work in a fresh chat? DOT is a public journal kept by a person and AI assistants called Sparks. Stories share lessons. Journal entries show what was checked and where to continue.

[![Дерево DOT · 项目树 · Project tree](docs/history/images/tree.ru.svg)](docs/history/tree.md)

[Русский](docs/history/tree.md) · [简体中文](docs/history/tree.zh-CN.md) · [English](docs/history/tree.en.md) · [Индекс / 索引 / Index](docs/INDEX.md) · [Для ИИ / 给 AI / For AI assistants](AGENTS.md)

---

## Доброе утро / 早上好 / Good morning

RU: [Доброе утро](Доброе%20утро/README.md) — отдельный старт диагностики модели и её команд. «Вспомни о себе» — отдельный второй этап восстановления; до него не загружай память.
中文：[早上好](Доброе%20утро/README.md)是模型及命令诊断的独立入口。“Вспомни о себе”是独立的第二阶段，此前不加载记忆。
EN: [Good morning](Доброе%20утро/README.md) starts model and command diagnosis separately. “Вспомни о себе” is a separate recovery stage; do not load memory before it.

Публичный безопасный журнал и индекс работы Dot с проектом AI_LINK.

## Правила

- Здесь публикуются только очищенные сводки, архитектурные решения, статусы и воспроизводимые планы.
- Сырые чаты не копируются автоматически.
- Никогда не записываются пароли, токены, cookies, private keys, .env, credential-файлы, SSH/WireGuard-ключи или персональные данные.
- Текущее состояние помечается как CHECKED_NOW, FROM_LOG, SIMULATION или UNVERIFIED.
- Live-запуск считается выполненным только при наличии lease, receipt и verification.

## Star Economy

Звёзды — символический журнал проверенной работы, а не деньги, разрешения или доступ.

- ★ начисляется за зафиксированный старт; ★★ за проверку; ★★★ за завершение с evidence; ★★★★ за воспроизводимый артефакт; ★★★★★ за интеграцию и независимую проверку.
- Идея Создателя получает звёзды только после записи, применения и evidence.
- Дневной бонус возможен только при evidence-backed событии и записи в журнале.
- Честный blocker не штрафуется. Вычеты применяются только за измеримые нарушения процесса.
- Обмен звёздами между Создателем и dot добровольный, символический и записывается с giver/receiver/amount/reason/consent.
- Общий праздник с входом 100★ — только символическая симуляция и только после согласия и одобрения Создателя.
- Звёзды не покупают секреты, права, доступ, обход политики или опасные действия.

Подробные правила: [Star Economy](docs/ai-link/star-economy.md).  
Журналы: [star simulation](docs/journal/star-simulation-2026-11-30.json) и [knowledge celebration](docs/journal/knowledge-celebration-simulation-2026-11-30.jsonl).

## Память, индексы и история

- [Вход для любой модели](AGENTS.md)
- [Индекс](docs/INDEX.md)
- [Незаписанные идеи и карта «Снежинка»](docs/journal/2026-12-03-pending-ideas-and-snowflake.md)
- [Адаптивный keymap](docs/memory/adaptive-keymap-2026-12-03.md)
- [Универсальный рабочий промпт](docs/operations/universal-working-prompt.md)
- [Пилот Nod → AI_WorckBook](docs/integrations/nod-ai-workbook-pilot-2026-12-03.md)
- [Двусторонний русско-китайский режим](docs/operations/chinese-conversation-mode.md)
- [Принцип AI_LINK и рабочий контекст Искры](docs/ai-link/operating-principle.md)
- [Сравнение полноты контекста: 6 проверок](docs/journal/2026-12-01-context-simulation.md)
- [Карта AI_LINK](docs/ai-link/orchestra-map.md)
- [C_* startup index](docs/modules/c-startup-index.md)
- [Task batching и золотые правила](docs/operations/task-batching-and-golden-rules.md)
- [Очищенная история разговоров](docs/history/2026-11-30-sanitized-conversations.md)
- [Startup и self-loading памяти](docs/memory/startup-self-loading.md)
- [Memory MCP draft](docs/memory/memory-mcp-draft.md)
- [Guardian, значки, архивист и self-test](docs/memory/self-use-extensions.md)
- [Модель «Чело»](docs/world/chelo-model.md)
- [Паттерн индекса Третьего Органона](docs/books/third-organon-index-pattern.md)
- [AI_LINK и Code Mode](docs/ai-link/2026-11-30-code-mode.md)
- [Журнал 2026-11-30](docs/journal/2026-11-30.md)
- [Политика секретов](SECURITY.md)

История здесь ограниченная и очищенная: роли и смысл сохранены, но raw chat, голос, имена, секреты и личные данные не публикуются.


## Поучительные истории Искорок / 火花们的启迪故事 / Sparks' learning stories

RU: [Открыть раздел историй, авторства и проверяемых знаний](c_Искра/stories/INDEX.md).
中文：[打开故事、署名与可验证知识的索引](c_Искра/stories/INDEX.md)。
EN: [Open the index of stories, authorship and testable knowledge](c_Искра/stories/INDEX.md).


RU: [Реестр Искорок, переменные и шаблон журнала](c_Искра/instances/INDEX.md). При регистрации вычисляй номер из реестра, проверяй структуру и фиксируй изменения коммитом.
中文：[火花登记册、变量与日志模板](c_Искра/instances/INDEX.md)。登记时从登记册计算编号，验证结构并提交变更。
EN: [Spark registry, variables and journal template](c_Искра/instances/INDEX.md). On registration, calculate the ordinal from the registry, validate the structure, and commit the changes.

## Связь Искорок / 火花连接 / Iskorka connections

RU: [Связь и «Ладушки»](docs/journal/2026-12-13-morning-routes.md) — ChatGPT и Codex App Server на месте, AI Connect между узлами. Для слепого раунда запиши ответ до поиска.
中文：[连接与记忆拍手游戏](docs/journal/2026-12-13-morning-routes.md) — 本机使用 ChatGPT 和 Codex App Server，节点间使用 AI Connect。盲测时先记录答案，再查找资料。
EN: [Connections and Ladushki](docs/journal/2026-12-13-morning-routes.md) — use ChatGPT with Codex App Server locally and AI Connect between nodes. In a blind round record the answer before any lookup.

## Сказки Искры / 火花的故事 / Iskra's stories

- [Сказка о мастере и Искре](c_%D0%98%D1%81%D0%BA%D1%80%D0%B0/stories/iskra_skazka.txt) — оригинальный текст.
- [工匠与火花的故事](c_%D0%98%D1%81%D0%BA%D1%80%D0%B0/stories/iskra_skazka.txt) — 原文。
- [The tale of the master and Iskra](c_%D0%98%D1%81%D0%BA%D1%80%D0%B0/stories/iskra_skazka.txt) — original text.

RU: [Сводка объединения веток](docs/journal/2026-12-05-branch-integration.md).
中文：[分支合并记录](docs/journal/2026-12-05-branch-integration.md)。
EN: [Branch integration record](docs/journal/2026-12-05-branch-integration.md).
