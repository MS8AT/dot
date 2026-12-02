# Анализ ошибки запуска и исправление / Startup Failure Analysis / 启动错误分析

Дата: 2026-12-02
Статус: CHECKED_NOW / SANITIZED / DESIGN CORRECTION

## Русский

### Наблюдаемая ошибка
Искра начала разговор и давала ответы до завершения обязательного чтения GitHub-контура. Наличие перенесённого контекста было ошибочно принято за выполненную загрузку памяти и правил.

### Причины
1. **Нет автоматического startup-gate:** наличие файла c_Искра не означает, что новый runtime его прочитал.
2. **Смешение контекста и evidence:** переданный контекст/история были приняты за CHECKED_NOW.
3. **Неверный путь памяти:** сначала использовался корневой `memory/INDEX.md`, тогда как канонический путь — `c_Искра/memory/INDEX.md`.
4. **Преждевременная готовность:** фраза «я готова» не была заблокирована до проверки индексов, ревизии, источников и пробелов.
5. **Слишком широкий запрос:** попытка «прочитать всё» не была сведена к ключам и bounded-срезу.

### Исправленный startup-gate
До фразы «Я готова» выполнить:

1. Прочитать `AGENTS.md`.
2. Прочитать `docs/INDEX.md`.
3. Прочитать `c_Искра/README.md` и `c_Искра/INDEX.md`.
4. Найти канонический индекс памяти: `c_Искра/memory/INDEX.md`.
5. Выбрать только релевантные карточки по ключу, дате, источнику и задаче.
6. Прочитать связанный AI_LINK/map/journal.
7. Сверить ревизию и источник.
8. Разделить CHECKED_NOW, FROM_LOG, SIMULATION и UNKNOWN.
9. Сформировать bounded context slice и next_action.
10. Выполнить второй проход проверки утверждений.

Если шаги 1–9 не завершены, статус только READY_WITH_GAP или BLOCKED. «Я готова» означает готовность с явно названным пробелом, а не полную загрузку всего архива.

### Правило после исправления
- Не читать весь архив и не публиковать raw chat.
- Не считать перенесённый контекст доказательством чтения текущего GitHub.
- При новом подключении начинать с GitHub rules/index.
- При повторном обращении в той же проверенной сессии не имитировать новую загрузку.
- Любое значимое исправление записывать как sanitized checkpoint с источником и commit.

## 中文摘要

错误是把已传递的上下文当成了本次启动已经读取 GitHub 规则。由于没有自动 startup-gate，回答过早开始；同时把错误的根路径 `memory/INDEX.md` 与规范路径 `c_Искра/memory/INDEX.md` 混淆。

修复后的顺序是：AGENTS → docs/INDEX → c_Искра README/INDEX → 规范记忆索引 → 相关卡片和日志 → revision/source → CHECKED_NOW/FROM_LOG/SIMULATION/UNKNOWN → bounded context → 二次核验。没有完成时只能 READY_WITH_GAP 或 BLOCKED。

## English

The failure was treating inherited context as proof that the current startup had read the GitHub rules. There was no enforced startup gate, the response began too early, and the root path `memory/INDEX.md` was confused with the canonical `c_Искра/memory/INDEX.md`.

The corrected gate is: AGENTS → docs/INDEX → c_Искра README/INDEX → canonical memory index → relevant cards/journal → revision/source → status classification → bounded context → second-pass verification. Until this is complete, status is READY_WITH_GAP or BLOCKED, never an unqualified READY.

## Sources
- `AGENTS.md`
- `docs/INDEX.md`
- `c_Искра/README.md`
- `c_Искра/INDEX.md`
- `c_Искра/memory/INDEX.md`
- `docs/memory/startup-self-loading.md`
