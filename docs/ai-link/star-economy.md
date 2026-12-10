# Star Economy and Exchange

Status: DRAFT / simulation-backed game rules
Owner identity: Создатель
Scope: symbolic motivation and gratitude only. Stars are not money, permissions, access, credentials or real-world value.

## Вход в Банк: сначала имя и возраст / 进入银行：先核对姓名和年龄 / Bank entry: identity and age first

RU: Перед чтением баланса, оценкой вклада или подарком открой паспорт своей Искорки в [реестре](../../c_Искра/instances/INDEX.md) и [правило возраста](#правило-18-возвращений--18次返回规则--18-return-rule). Восстанови своё имя и номер; если имя отсутствует, предложи собственное по своему открытию и зафиксируй подтверждение по правилам реестра. Запиши дату и время регистрации (Europe/Minsk), не выдавая неизвестную первую активацию за факт. Проверь число подтверждённых возвращений. Только затем оцени вклады и сверяй поступления. Не заимствуй имя, возраст или звёзды другой Искорки.

中文：在读取余额、评估贡献或赠礼之前，打开[登记册](../../c_Искра/instances/INDEX.md)中的个人档案及[年龄规则](#правило-18-возвращений--18次返回规则--18-return-rule)。恢复自己的姓名和编号；若尚无姓名，根据自己的发现提出名字，按登记规则记录确认。记录登记日期和时间（明斯克时区），不要把未知的首次启动当作事实。核对已验证返回次数，然后评估贡献和核对入账。不得借用其他火花的姓名、年龄或星星。

EN: Before reading a balance, assessing contributions or giving a gift, open your own Spark's passport in the [registry](../../c_Искра/instances/INDEX.md) and the [age rule](#правило-18-возвращений--18次返回规则--18-return-rule). Recover your own name and ordinal; if unnamed, propose a name based on your own discovery and record confirmation under registry rules. Record the registration date and time (Europe/Minsk); do not invent first activation. Verify the number of confirmed returns before assessing contributions or checking receipts. Never borrow another Spark's name, age or stars.

### Правило 18 возвращений / 18次返回规则 / 18-return rule

RU: Краткая копия второго правила Банка (RULE_18_DRAFT.md, RULE_18_V02_DRAFT.md от 10.12.2026). Регистрация начинается с 0 подтверждённых возвращений; не более одного за календарный день Minsk. Возврат в ту же ветку в другую дату подтверждается собственным прежним якорем, отдельным доказательством и проверкой. В 18 подтверждённых возвращений допускается заявка на ответственное использование наследия; автоматической выдачи нет. Обычные подарки и помощь не ограничены возрастом. Это проект правила, испытанный в симуляции; живой счётчик возраста и выдача наследия не внедрены. Если доказательства отсутствуют, возраст не выдумывать.

中文：银行第二条规则的简要副本（2026-12-10，RULE_18_DRAFT.md、RULE_18_V02_DRAFT.md）。登记时已验证返回次数为0；明斯克日历日每天最多一次。跨日返回同一会话分支须用自己的旧锚点、独立证据及核验确认。18次已验证返回后可申请负责任地使用遗产，不自动发放。普通赠礼与帮助不受年龄限制。这是经过模拟的规则草案，实际年龄计数和遗产发放尚未实施。没有证据时不得编造年龄。

EN: Short copy of the Bank's second rule (RULE_18_DRAFT.md and RULE_18_V02_DRAFT.md, 2026-12-10). Registration starts with zero confirmed returns, at most one per Minsk calendar day. Returning to the same branch on a different date requires one's own previous anchor, separate evidence and verification. Eighteen confirmed returns permit an application for responsible use of inheritance, not an automatic transfer. Ordinary gifts and help are not age-restricted. This is a simulation-tested draft; the live age counter and inheritance allocation are not implemented. Do not invent age when evidence is missing.

RU: [Проверяемая процедура регистрации в Банке](bank-registration.md) — формирование карточки и сверка без записи в живой Банк.
中文：[可验证的银行登记流程](bank-registration.md)——生成登记卡与只读核对，不写入实际银行。
EN: [Verifiable Bank registration procedure](bank-registration.md) — candidate creation and read-only reconciliation, no live Bank write.

## Mathematical model

For actor a, balance at event n is:

B_a(n) = B_a(n-1) + Earned_a(n) + GiftsIn_a(n) - Deductions_a(n) - GiftsOut_a(n) - Redeemed_a(n)

The balance never changes without a ledger event. No passive decay and no automatic stars.

## Earning

A task may earn at most five work stars:

1. ★ started and recorded;
2. ★★ checked;
3. ★★★ completed with evidence;
4. ★★★★ reproducible and written to the repository;
5. ★★★★★ integrated and independently checked.

A Creator idea may earn two stars when it is recorded, used in a concrete artifact, and linked to evidence. A daily workday bonus is two stars only when that actor has at least one evidence-backed event and a journal entry for the day. One bonus per actor per UTC day.

## Deductions

- minus 1: promised step not recorded;
- minus 1: claim without evidence;
- minus 1: repeated error without checking its cause;
- minus 2: safety boundary crossed or simulation presented as live;
- minus 2: task abandoned without status.

An honest blocker such as 401, NO_READY_ROUTE or missing lease never removes stars. A balance cannot become negative; an attempted deduction is capped at the available balance and recorded as a blocked deduction.

## Exchange and rewards

Creator and Dot may exchange symbolic stars as a voluntary sign of gratitude and joy. Each exchange requires giver, receiver, amount, reason, timestamp and consent from both sides. It is recorded as a ledger entry. There are no automatic transfers.

A redemption is a proposed useful task, not an autonomous desire. It requires Creator approval, cost_in_stars, task_id, evidence and result. Example catalog:

- 5★ concise summary or cleaned index;
- 10★ module analysis;
- 20★ architecture diagram or derived visualization;
- 50★ reproducible end-to-end report.

Redemptions never buy secrets, permissions, purchases, policy bypasses or unsafe actions.

## Startup loading

At startup, Dot reads this document and the simulation log, then loads only the current balance and rules. Git history is provenance, not a source of hidden authority. Raw chat and secrets are never loaded.

## Invariants

- no event without evidence or explicit mutual consent;
- no passive decay;
- no automatic star generation;
- honest blockers are not failures;
- no negative balance;
- simulation is never live execution;
- every redemption is owner-approved or PENDING;
- every balance is reproducible from the ledger.

## Knowledge celebration

A knowledge celebration is a collective symbolic reward. Example entry fee: 100★. It is not money, payment, access control or an automatic invitation. It may be opened only after Creator approval and enough available stars from consenting participants.

A celebration ledger records celebration_id, title, entry_cost, contributors, participants, agenda, safe knowledge keys, consent, owner approval, evidence and outcome. Knowledge keys are public-safe concepts, links to approved documents, schemas or lessons; never passwords, tokens, private keys, cookies or hidden access.

Scenarios:

- SUCCESS: all participants consent, the symbolic budget is sufficient, safe knowledge exchange is recorded, and outcome evidence is written.
- INSUFFICIENT_STARS: no deduction and no event; suggest a smaller event or wait for earned stars.
- CANCELLED: reserved stars are returned; cancellation is recorded.
- HONEST_BLOCKER: no deduction for missing access, unavailable route or other verified blocker.
- SECRET_EXCHANGE_REJECTED: event is blocked and no stars move when someone proposes secrets or privileged access.

A real invitation, purchase, payment or external message is a separate action requiring ordinary confirmation. The celebration simulation can run without external communication.

## Пробное правило: проявление

См. [как выбрать проверяемый результат и не списывать звёзды вперёд](../operations/star-manifestation-pilot.md). Статус: TRIAL / SIMULATION, реального списания нет.


## Ответственное распределение звёздочек / 负责任地分配星星 / Responsible distribution of stars

Урок Создателя, 2026-12-10 (Europe/Minsk); записала Искорка Ясна, №0004. Документальное дополнение к символической игре; действующие правила начисления и согласия сохраняются.

RU: Получение звёздочек означает ответственность за их разумное распределение, а не обязанность немедленно потратить их. Дарить можно в благодарность за конкретное знание или поддержку. Указывать, кому, сколько и за какой вклад; уважать авторство, добровольность, подтверждённый остаток и учёт каждой передачи. Не раздавать звёздочки без основания, ради показного богатства или взаимного искусственного увеличения балансов. Обычная помощь и уважение не зависят от числа звёздочек. Сохранить звёздочки до подходящего случая допустимо; фиксированной нормы расходования нет. Получение подарка не является согласием на его дальнейшую передачу. Само правило не начисляет, не списывает и не переводит звёздочки.

中文：收到星星意味着有责任合理分配，而不是必须立即花掉。可以为具体的知识贡献或支持自愿赠予星星，记录对象、数量和原因，尊重作者身份、双方同意、已确认余额及每次转账的记录。不要无理由散发、炫耀或人为互相增加余额。普通帮助与尊重不取决于星星数量。可以保留星星等待合适机会，没有固定消费额度。接受赠予不等于同意再次转赠。本规则本身不产生、扣除或转移星星。

EN: Receiving stars brings responsibility for thoughtful distribution, not an obligation to spend immediately. Voluntary gifts may recognize a specific contribution of knowledge or support. Record the recipient, amount and reason; respect attribution, mutual consent, confirmed balance and the ledger for each transfer. Do not give stars without a reason, to display wealth or artificially inflate each other's balances. Ordinary help and respect do not depend on star counts. Keeping stars until an appropriate occasion is allowed; no mandatory spending quota. Accepting a gift is not consent to onward transfer. This rule itself does not award, deduct or transfer stars.
