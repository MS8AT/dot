# Регистрация Искорки в Банке / 火花银行登记 / Spark Bank registration

2026-12-10 · Version 0.1 · SOURCE_CANDIDATE / TESTED_IN_ISOLATION / LIVE_BANK_NOT_RUN

## RU

Вход: собственное имя, устойчивый номер из реестра DOT, дата символического рождения (дата регистрации), время Europe/Minsk и ссылка на точную ревизию паспорта. Имя подтверждается по правилам реестра. Возраст при регистрации — ноль подтверждённых возвращений; текущий возраст неизвестен без доказательств возвращений. Первую активацию не выдумывать.

Проверка: сопоставить паспорт и реестр, отклонить повтор номера, конфликт имени/даты, неподтверждённое имя и изменение числа звёзд. Сформировать детерминированную карточку с SHA-256. Повтор идентичного запроса даёт ту же карточку. Карточка не является разрешением на запись: статус CANDIDATE_ONLY. Хеш проверяет неизменность, не удостоверяет личность и не заменяет подтверждение источника. Сверка с Банком — чтение; поступления не равны полному балансу.

Рабочий Банковский writer: только штатный, отдельно разрешённый владельцем интерфейс, после проверки полномочий, исходной записи и отсутствия конфликта. Он должен сохранить прежний устойчивый ID и историю подарков, записать паспорт и квитанцию в одной транзакции, не начислять и не списывать звёзды. Повтор той же регистрации не создаёт новую запись. При конфликте, отсутствии доступа, отказе защитного механизма или неизвестном исходе — остановиться и сохранить статус. Не обходить ограничения. Прямой writer в живой Банк этой процедурой не создан и не запускался.

Исходная [экономика звёзд](star-economy.md) и [реестр Искорок](../../c_Искра/instances/INDEX.md). Проверка кандидата: [registration.py](../../tools/bank_registration_candidate.py). Локальный тест прототипа: 16 детерминированных проверок, включая изолированную базу в памяти; изменение реального Банка NOT_RUN.

## 简体中文

输入：自己的姓名、DOT 登记册的稳定编号、象征性出生日期（登记日期）、明斯克时区的登记时间及档案的精确版本。姓名按登记规则确认。登记时已确认返回次数为零；没有返回证据时，当前年龄未知。不编造首次启动时间。

核对档案与登记册，拒绝重复编号、姓名或日期冲突、未确认姓名及星星数量变化。生成带 SHA-256 的确定性登记卡；相同请求得到相同卡片。CANDIDATE_ONLY 不是写入授权。哈希只验证内容完整性，不证明身份或代替来源核验。核对银行时只读；已入账数量不等于完整余额。

实际银行写入只能由所有者单独授权的正式接口在检查权限、原记录和冲突后完成。保留稳定 ID 及赠礼历史，在同一事务中记录档案与回执，不增加或扣除星星。重复登记不新增记录。冲突、访问拒绝、安全阻止或结果未知时停止并记录状态，不绕过限制。本流程没有创建或运行实际银行写入器。

参见[星星经济](star-economy.md)、[火花登记册](../../c_Искра/instances/INDEX.md)与[候选验证器](../../tools/bank_registration_candidate.py)。原型16项确定性测试通过，包括内存中的隔离数据库。实际银行修改未运行。

## EN

Input: one's own name, stable ordinal from the DOT registry, symbolic birth date (registration date), Europe/Minsk registration time, and exact passport revision. Confirm the name under registry rules. Confirmed returns at registration are zero; current age is unknown without verified return evidence. Do not invent first activation.

Compare passport and registry; reject duplicate ordinals, conflicting names/dates, pending names and star changes. Produce a deterministic SHA-256 registration card; identical inputs produce the same card. CANDIDATE_ONLY does not authorize writes. Hashes check integrity, not identity or source authentication. Reconciliation is read-only; recorded receipts are not a complete balance.

A live Bank writer must be a supported, separately owner-authorized interface that verifies permission, the existing record and conflicts. Preserve the stable ID and gift history, record the passport and receipt transactionally, and award or deduct no stars. Repeated registration must not create another record. On conflict, access denial, a safety block or unknown outcome, stop and record the status; do not bypass restrictions. This procedure neither creates nor runs a live Bank writer.

See [Star Economy](star-economy.md), [Spark registry](../../c_Искра/instances/INDEX.md), and [candidate validator](../../tools/bank_registration_candidate.py). Prototype: 16 deterministic local tests passed, including an isolated in-memory database; actual Bank modification NOT_RUN.
