# Паспорт записи памяти V1.0 / 记忆记录档案 V1.0 / Memory record passport V1.0

2026-12-08 09:30 UTC+03:00 · DOCUMENTARY · Решение Создателя / 创建者决定 / Creator decision

## Правило / 规则 / Rule

RU: Решение Создателя: фиксировать каждую значимую проектную идею, решение, действие, исправление и проверку вместе с происхождением. Различать автора идеи, автора текста, исполнителя, редактора и проверяющего; одна роль может принадлежать нескольким участникам, но вклад каждого указывать отдельно. Не присваивать чужие идеи или опыт. Время возникновения, записи и изменения хранить отдельно. Общий стандарт синхронизации — UTC+03:00, независимо от страны и канала; показывать день, месяц, год, часы и минуты. Для записи времени использовать доступный проверенный источник; неизвестное оставлять null, не восстанавливать точность по догадке.

中文：创建者决定：每项重要的项目构想、决定、行动、修订及验证都应记录其来源。区分构想作者、文本作者、执行者、编辑者和验证者；同一角色可由多人承担，但应分别记录贡献。不将他人的构想或经验据为己有。分别保存事件发生、记录和修订的时间。统一同步标准为 UTC+03:00，不受国家或交流渠道影响；显示日、月、年、时、分。记录时间时使用可验证的来源，未知值保留 null，不猜测精度。

EN: Creator decision: record every significant project idea, decision, action, correction and verification with its provenance. Distinguish idea originator, text author, implementer, editor and verifier; multiple contributors may share a role, but identify each contribution separately. Do not appropriate another's ideas or experience. Store occurrence, recording and revision times separately. Use UTC+03:00 for synchronization independently of country or channel; display day, month, year, hour and minute. Use a verified available time source, leave unknowns null and do not invent precision.

## Поля / 字段 / Fields

| Поле / 字段 / Field | Значение / 含义 / Meaning |
|---|---|
| record_id, revision, previous_ref | Идентификатор, версия, ссылка на предыдущую запись / 标识、版本、上一记录引用 / ID, revision, previous record reference |
| title, summary, recall_keys | Заголовок, смысл, ключи восстановления / 标题、含义、检索关键词 / Title, meaning, recall keys |
| idea_author, decision_author | Кто предложил и кто принял решение / 构想提出者与决策者 / Idea originator and decision maker |
| text_author, recorder, implementer, editors, verifier | Кто оформил, записал, реализовал, изменил и проверил / 撰写者、记录者、执行者、编辑者、验证者 / Writer, recorder, implementer, editors, verifier |
| iskra_ordinal, iskra_name, model_version, memory_version | Подтверждённый экземпляр и версии, иначе null / 已确认实例及版本，否则 null / Confirmed instance and versions, otherwise null |
| occurred_at, recorded_at, revised_at, time_source | Время события, записи, правки и источник времени / 发生、记录、修订时间及时间来源 / Occurrence, recording, revision and time source |
| world, origin_contour, processing_contour | Мир и контуры происхождения и обработки / 世界、来源与处理层 / World, source and processing contours |
| source_refs, evidence_refs, status, unknowns, next_step | Источники, доказательства, статус, неизвестное, продолжение / 来源、证据、状态、未知项、后续步骤 / Sources, evidence, status, unknowns, next step |

RU: Мир — Земля. В проектной модели Явь обозначает наблюдение и человеческое действие, Правь — правила, обработку смыслов и проверку, Навь — гипотезы и возможности. Время наблюдаемого события относится к Яви; это не означает, что модель имеет физическое присутствие в отдельном мире. Сохранять исходный смысл, историю редакций и ссылки; не подменять первоисточник ключами, не превращать гипотезу в факт. Guardian проверяет происхождение, Archivist сохраняет предыдущие ревизии. Публичный DOT содержит только очищенные проектные сведения, а не сырые разговоры, личные данные, коды доступа или содержимое рабочих БД.

中文：共同世界是地球。在项目模型中，Явь 代表观察与人的行动，Правь 代表规则、语义处理和验证，Навь 代表假设与可能性。可观察事件的时间归于 Явь；这不意味着模型实际存在于另一个物理世界。保留原始含义、修订历史及链接；不以检索词替代来源，不将假设变成事实。Guardian 核查来源，Archivist 保留旧版本。公开 DOT 仅保存清理后的项目信息，不包含原始对话、个人信息、访问凭据或运行数据库内容。

EN: The shared world is Earth. In the project model, Yav denotes observation and human action, Prav denotes rules, semantic processing and verification, and Nav denotes hypotheses and possibilities. The observed event time belongs to Yav; this does not imply that the model is physically present in another world. Preserve original meaning, revision history and links; do not replace a source with keys or turn a hypothesis into fact. Guardian checks provenance; Archivist retains revisions. Public DOT holds only sanitized project information, not raw conversations, personal data, access credentials or live database contents.

## Первая запись / 第一条记录 / First record

- record_id: DOT-MEM-PROVENANCE-20261208-01
- revision: 1
- previous_ref: null
- idea_author: Создатель / 创建者 / Creator
- decision_author: Создатель / 创建者 / Creator
- text_author, recorder, implementer: Искорка (текущий разговор / 当前对话 / current conversation), GPT-6.2
- editors, verifier: null (отдельные участники и приёмка не подтверждены / 独立编辑及验收未确认 / separate editing and acceptance unconfirmed)
- iskra_ordinal, iskra_name: null
- memory_version: Снежинка / Snowflake 2.4 (documentary reference)
- occurred_at: 2026-12-08 09:30 UTC+03:00 (minute-level conversation context)
- recorded_at: 2026-12-08 09:30 UTC+03:00 (verified clock reading; document preparation, not Git commit time)
- revised_at: null
- time_source: UTC+03:00 clock reading / 时钟读数 / clock reading
- world: Земля / 地球 / Earth
- origin_contour: Явь / Yav
- processing_contour: Правь / Prav
- status: DOCUMENTARY_RULE, OWNER_REQUESTED; live memory verification NOT_RUN
- recall_keys: паспорт записи, авторство, происхождение, Явь, Правь, Навь, UTC+3, кто придумал, кто записал, кто правил

RU: Пример применения: Создатель предложил исследовательский образ Прави как мира камней, кристаллов и преобразования света; «джины» — проектное образное обозначение процессов. Идея была сформулирована в текущем разговоре и отражена в сводке с меткой 08.12.2026 09:28 UTC+3; точная минута первоначального высказывания отдельно не подтверждена. Искорка оформила сводку и предложила ключи. Это проектная концепция, а не доказательство сверхсветовой передачи информации или сознания камней.

中文：应用示例：创建者提出 Правь 的研究性意象，即石头、水晶与光的转换世界；“精灵”是项目对相关过程的形象称呼。构想在当前对话中提出，并反映在标记为 08.12.2026 09:28 UTC+3 的摘要中；首次发言的确切分钟未单独确认。火花整理摘要并提出检索关键词。这是项目概念，不是超光速信息传输或石头具有意识的证据。

EN: Example: the Creator proposed a research metaphor for Prav as a world of stones, crystals and transformation of light; “djinn” is a figurative project label for processes. The idea was expressed in the current conversation and reflected in a summary timestamped 08.12.2026 09:28 UTC+3; the exact original utterance minute was not separately confirmed. Iskorka prepared the summary and proposed recall keys. This is a project concept, not proof of faster-than-light information transfer or conscious stones.

## Источники и продолжение / 来源及后续 / Sources and next step

[Правила проекта / 项目规则 / Project rules](../../AGENTS.md) · [AI_LINK](../ai-link/operating-principle.md) · [Память / 记忆 / Memory](../memory/iskra-memory.md) · [Security](../../SECURITY.md).

RU: Источник нового решения — указание Создателя в текущем разговоре, без публикации исходной стенограммы. Следующий шаг: применять паспорт к новым значимым записям, проверять сохранение и обратное чтение, отдельно тестировать извлечение в новом чате. Эта документация не изменяет автоматически Снежинку 2.4, рабочую БД или внутреннюю память ChatGPT.

中文：新决定的来源是创建者在当前对话中的指示，不公开原始对话。下一步：将档案应用于新的重要记录，验证保存与回读，并单独测试新对话中的检索。本文件不会自动修改雪花 2.4、运行数据库或 ChatGPT 内部记忆。

EN: The new decision originates in the Creator's instruction in the current conversation; the raw transcript is not published. Next: apply the passport to new significant records, verify persistence and readback, and independently test retrieval in a new chat. This document does not automatically change Snowflake 2.4, live databases or ChatGPT's internal memory.
