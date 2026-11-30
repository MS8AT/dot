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