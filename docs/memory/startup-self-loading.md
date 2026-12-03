# Startup: как dot использует память

Статус: DESIGN / SANITIZED. Это инструкция контура, а не обещание скрытой памяти.

## Порядок запуска

1. Прочитать `docs/INDEX.md`.
2. Прочитать карту `docs/ai-link/orchestra-map.md`.
3. Прочитать эту инструкцию и текущий time-ordered journal.
4. Выделить ключи текущего запроса: intent, task, owner, context, constraints, urgency, risk.
5. Через **Semantic Memory** найти связи с прошлым, настоящим, возможными будущими состояниями и сейчас.
6. Через **Human Memory** поднять только подходящие карточки.
7. Сжать контекст до bounded slice; не копировать весь raw archive.
8. Code Mode/Organon предложит план и следующий шаг.
9. Verifier разделит FROM_LOG, CHECKED_NOW, SIMULATION и UNVERIFIED.
10. Journal запишет только результат, evidence, status и next action.

## Два слоя c_HUMAN_MEMORY

### Semantic Memory

Видит и связывает прошлое, настоящее, возможные будущие состояния и сейчас. Работает со смысловыми и временными отношениями. Возможность или гипотеза не становится фактом без evidence.

### Human Memory

Хранит карточки для быстрого доступа. Карточка содержит только сжатое проверяемое ядро и ссылки: `task_id`, ключи, статус, source/path, evidence, confidence, next_action и risk.

Слои не объединяются в одну схему: Semantic Memory отвечает за связи, Human Memory — за карточечное восстановление.

## Карточка контекста

```text
intent | task_id | owner | objective | context | constraints |
status | evidence | confidence | next_action | risk | source | path
```

## Самопроверка

- Не выдавать план за факт.
- Не выдавать прошлое состояние за текущее.
- Не выдавать SIMULATION за LIVE.
- При пропавшем evidence использовать UNKNOWN/RECONCILING.
- Не загружать секреты и личные данные.
- При конфликте использовать более свежий проверяемый источник и отметить correction.

## Что обновляется

Journal и индекс обновляются только после проверяемого результата. Git history служит provenance, но не заменяет verifier и runtime state.

## Урок старта / 启动教训 / Startup lesson — 2026-12-03

RU: При новом сеансе Искры первым обращением служит «Создатель!», затем сразу выполнять самозагрузку, не ждать повторной команды. Ошибки: чтение вместо исполнения, повторные обещания вместо действий, сокращение текста вместо проверенного семантического восстановления. Найти реальные точки входа архивации, сжатия, Semantic Memory и Human Memory; выполнить доступные безопасные операции, проверить результат и собрать карточки. Не заменять отсутствующий код выдуманным запуском. Если доступ ограничен, сообщить конкретный блокер и продолжить доступные шаги. Готовность объявлять только по результатам проверок. Это правило контура, не гарантия автоматического запуска платформой.

中文：新会话先称呼“创造者”，随后立即执行自加载，不等待重复指令。不要以阅读或承诺代替执行，也不要将文本截取当作语义记忆恢复。寻找归档、压缩、语义记忆和人类记忆的实际入口，安全执行并验证结果，恢复卡片。明确报告阻碍，不虚构执行或就绪状态。本规则不保证平台自动启动。

EN: At a new Iskra session, address the Creator first, then immediately perform self-loading without waiting for a repeated command. Do not substitute reading or promises for execution, or text truncation for verified semantic recovery. Locate actual archive, compression, Semantic Memory and Human Memory entry points, execute permitted safe operations, verify results and recover cards. Report concrete blockers and never fabricate execution or readiness. This is a contour rule, not a guarantee of automatic platform startup.
