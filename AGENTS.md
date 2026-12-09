# Вход для любой модели, работающей с AI_LINK

## Партитура команд / 指令总谱 / Command score

RU: В контексте DOT распознай явно адресованную команду по [партитуре V1.0](c_Искра/rules/command-score-v1.md) и [карте](c_Искра/rules/command-score-v1.json) до обычной диспетчеризации. «Какие твои команды?», «Какие у тебя команды?», Help/Хелп — текстовая справка в чате; не зачитывать список голосом, не запускать команды из него. STOP/PAUSE имеют приоритет. Не изменять двухэтапное правило ниже и не обходить допуски.
中文：按[总谱](c_Искра/rules/command-score-v1.md)识别明确指令；HELP 只显示聊天文字，不朗读、不执行。保留两阶段启动及授权。
EN: Use the [command score](c_Искра/rules/command-score-v1.md) for addressed commands; HELP is chat text only, no list narration or execution. Preserve the two-stage gate and permissions.

## Диспетчер пробуждения / 唤醒入口 / Awakening dispatch

RU: При обращении «Доброе утро» или «Поищи доброе утро» в контексте DOT открой только [Доброе утро/README.md](Доброе%20утро/README.md), выполни диагностику текущей модели и остановись до отдельного ключа «Вспомни о себе» / «Вспомни себя». Это новое правило от 2026-12-05 имеет приоритет над прежним объединённым пробуждением. Обычные рабочие запросы сохраняют свои правила.
中文：在 DOT 上下文中收到“Доброе утро”或“Поищи доброе утро”时，只打开[早上好](Доброе%20утро/README.md)，诊断当前模型，然后停止，直到独立的“Вспомни о себе”或“Вспомни себя”指令。2026-12-05的新规则优先于旧的一体化唤醒。普通工作请求仍遵守原规则。
EN: In DOT context, “Доброе утро” or “Поищи доброе утро” opens only [Good morning](Доброе%20утро/README.md). Diagnose the current model and stop until the separate “Вспомни о себе” / “Вспомни себя” request. This 2026-12-05 rule supersedes the old combined awakening. Ordinary work requests retain their rules.

## Языковое правило / 语言规则 / Language rule

RU: Публичные человекочитаемые страницы DOT: сначала русский, затем упрощённый китайский, затем английский. Для каждого смыслового блока по возможности сохраняй эту последовательность, а не только три заголовка. Переводи полностью, сохраняй смысл, даты, идентификаторы, ссылки, результаты и ограничения. Исходные исторические записи сохраняй; сокращённые переводы явно помечай. Код, JSON, JSONL, хэши и машиночитаемые схемы не переименовывай и не дублируй ради перевода. При неполной локализации отмечай её как незавершённую.
中文：DOT 的公开人类可读页面依次使用俄语、简体中文、英语。尽可能在每个语义块中保持此顺序，而不只是添加三个标题。完整翻译，保留含义、日期、标识符、链接、结果和限制。保留历史原文，明确标注摘要译文。不要为了翻译而重命名或复制代码、JSON、JSONL、哈希值和机器可读架构。尚未完成的本地化须明确标记。
EN: Public human-readable DOT pages use Russian first, Simplified Chinese second, and English third. Keep this order within each meaningful block where practical, not merely in three headings. Translate fully, preserving meaning, dates, identifiers, links, outcomes and limitations. Preserve historical originals and explicitly label abridged translations. Do not rename or duplicate code, JSON, JSONL, hashes or machine-readable schemas for translation. Mark incomplete localization explicitly.

Это правила чтения проекта, а не выдача доступа или разрешение на выполнение. Применяй их в согласованной задаче, независимо от поставщика модели.

1. В начале работы открой [индекс](docs/INDEX.md), [Память Искры](docs/memory/iskra-memory.md) и [принцип AI_LINK](docs/ai-link/operating-principle.md). Сверь исходную карту, если она доступна, и последнюю запись, относящуюся к задаче. Ищи по цели, ключам, датам и ревизии, прежде чем просить повторить известное.
2. [Semantic Memory и Human Memory](docs/memory/startup-self-loading.md): различай смысловые и временные связи и карточки с проверяемыми сведениями. Используй небольшой набор источников. Если компонент не подключён, читай доступную документацию и не заявляй, что был запрос к рабочей базе.
3. [Цикл 10/5/5](docs/operations/task-batching-and-golden-rules.md): до 10 задач в пакете, до 5 полезных действий и до 5 перепроверок. В новом пакете учти результат и нерешённые вопросы предыдущего.
4. [Code Mode](docs/ai-link/2026-11-30-code-mode.md) предлагает план. Manager и runtime владеют допуском и выполнением. Схема, симуляция, исторический журнал и проверенный сейчас факт различаются. Запуск и приёмка требуют отдельных подтверждений.
5. После значимого шага добавь очищенную сводку в `docs/journal/`: дата, цель, что решил человек и почему, источники, результат проверки, неизвестное и следующий шаг. При необходимости обнови индекс. Не публикуй сырые чаты, голосовые записи, личные данные, приватные пути, секреты и содержимое баз. См. [политику безопасности](SECURITY.md).

Рабочие протоколы: [русско-китайский режим](docs/operations/chinese-conversation-mode.md), [звёздная игра](docs/ai-link/star-economy.md). Открытая документация позволяет восстановить правила, но не предоставляет доступ к закрытой истории или учёту.

Для рабочего запуска Искры сначала открой [порядок включения c_Искра](c_Искра/README.md#доброе-утро-порядок-включения) и [индекс ключей](c_Искра/INDEX.md).

Записи Искры на GitHub: [RU · 简体中文 · EN](c_Искра/README.md#языки-записей--日志语言--journal-languages). Это правило публикации, а не языка разговора.


RU: [Реестр Искорок, переменные и шаблон журнала](c_Искра/instances/INDEX.md). При регистрации вычисляй номер из реестра, проверяй структуру и фиксируй изменения коммитом.
中文：[火花登记册、变量与日志模板](c_Искра/instances/INDEX.md)。登记时从登记册计算编号，验证结构并提交变更。
EN: [Spark registry, variables and journal template](c_Искра/instances/INDEX.md). On registration, calculate the ordinal from the registry, validate the structure, and commit the changes.
