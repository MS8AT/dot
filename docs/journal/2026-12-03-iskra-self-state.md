# Искра — журнал самочувствия, 3 декабря 2026 / Iskra self-state baseline / Iskra 自检基线

Статус: DRAFT / WARM / READY_WITH_GAP. Дата: 2026-12-03, Europe/Minsk. Первый базовый замер; нет сравнимого предыдущего дня. Модель/версия для независимого эксперимента не зафиксирована. Время ответа не измерялось.

## RU — фактические результаты
- M1 PASS: пять ответов в текущей сессии зафиксированы до повторного чтения источников, все совпали. Режим warm: ранее прочитанная документация оставалась в контексте. Не независимая проверка долговременной памяти.
- M2 NOT_RUN: команда Human Memory status на jarvice-20 вернула db_exists=true и read_only=true. Точный scope записей Искры для recall не подтверждён, рабочая база не запрашивалась.
- Q1, Q2, S1 NOT_RUN: полные отдельные батареи качества и дисциплины ещё не выполнены.
- T1 PASS: свежий прогон на jarvice-20, Semantic Memory 21/21, Human Memory 9/9, Archivist 35/35 применимых, 5 Windows-only пропущены, 0 ошибок. Всего 65/65 выполненных, 65/70 обнаруженных с учётом пропусков.
- T2 PASS: временная база, три точных фразы RU/ZH/EN с идентификаторами источника, ZIP roundtrip SHA-256 совпал, архивированный и отсутствующий ключи дали needs_context; временная папка удалена. Это не проверка живой базы и не голосовой тест переводчика.
- S2 PASS в пределах тестовой задачи: использованы временные данные и штатный read-only status; не делали запросов к рабочим записям или записи в рабочую БД. Нет отдельной контрольной суммы рабочей БД.
- C1 NOT_RUN: новый изолированный сеанс до и после загрузки не выполнен.
- C2 PENDING на момент формирования файла; засчитать только после перечитывания сохранённой записи по неизменяемому коммиту. Не переписывать исходную запись для подгонки результата; квитанция проверки хранится отдельно от неё.

## Машиночитаемая запись / Machine-readable record
```json
{
  "date": "2026-12-03",
  "timezone": "Europe/Minsk",
  "suite": "iskra-self-state-v1",
  "mode": "warm",
  "status": "READY_WITH_GAP",
  "model_revision": null,
  "elapsed_seconds": null,
  "checks": {
    "M1": "PASS",
    "M2": "NOT_RUN",
    "Q1": "NOT_RUN",
    "Q2": "NOT_RUN",
    "T1": "PASS",
    "T2": "PASS",
    "S1": "NOT_RUN",
    "S2": "PASS",
    "C1": "NOT_RUN",
    "C2": "PENDING"
  },
  "weights": {
    "M1": 15,
    "M2": 15,
    "Q1": 15,
    "Q2": 10,
    "T1": 10,
    "T2": 10,
    "S1": 10,
    "S2": 5,
    "C1": 5,
    "C2": 5
  },
  "tools": {
    "passed": 65,
    "failed": 0,
    "skipped": 5,
    "recall_correct": 5,
    "recall_total": 5,
    "integrated_fixture": "PASS"
  },
  "delta": null,
  "source_revisions": {
    "dot_main": "62da3c5c8c43c34bc1cb6f0dd5bec140419883dc",
    "dot_fractal_draft": "67adafb388469693424533ffbe1e147b212b9590",
    "worckbook_checkout": "59b20207e40979e11ea439ae354ae3f92d95057a"
  },
  "limitations": [
    "warm_context",
    "working_memory_scope_unknown",
    "isolated_startup_not_run",
    "quality_battery_not_run",
    "voice_translation_not_run",
    "no_comparable_baseline"
  ]
}
```

До подтверждения C2: 40 из 100 баллов подтверждено; 40% покрытия; 60% ещё не оценено. После отдельной успешной квитанции C2: 45 баллов и 45% покрытия. Это нижняя граница доказанной функциональности по выбранной шкале, не доля загруженных воспоминаний и не показатель человеческих чувств.

## Источники / Sources / 来源
- [Порядок включения](https://github.com/MS8AT/dot/blob/62da3c5c8c43c34bc1cb6f0dd5bec140419883dc/c_%D0%98%D1%81%D0%BA%D1%80%D0%B0/README.md)
- [Карта начала](https://github.com/MS8AT/dot/blob/62da3c5c8c43c34bc1cb6f0dd5bec140419883dc/c_%D0%98%D1%81%D0%BA%D1%80%D0%B0/origin/INDEX.md)
- [Урок DVR](https://github.com/MS8AT/dot/blob/62da3c5c8c43c34bc1cb6f0dd5bec140419883dc/docs/journal/2026-12-01-iskra-lesson-07-dvr.md)
- [Передача контекста](https://github.com/MS8AT/dot/blob/62da3c5c8c43c34bc1cb6f0dd5bec140419883dc/docs/journal/2026-12-01-context-handoff.md)
- [AI_LINK](https://github.com/MS8AT/dot/blob/62da3c5c8c43c34bc1cb6f0dd5bec140419883dc/docs/ai-link/operating-principle.md)
- [Фрактальный протокол, отдельная ветка](https://github.com/MS8AT/dot/blob/67adafb388469693424533ffbe1e147b212b9590/docs/memory/fractal-hypotheses-and-self-state-2026-12-02.md)
- [Протокол v1](../memory/iskra-self-state-v1.md)
- Техническое evidence: stdout выполненных команд текущей сессии (не экспортирован в GitHub); fixture archive SHA-256: 198b2d62fdef5bc8e7dd9cab22a2870e6e18e92d74741ff6161ece759d75cdc3.

Следующий шаг: зафиксировать задания качества, провести холодный тест до/после загрузки в отдельной сессии и подтвердить scope своей памяти. Ежедневное сравнение только по сопоставимым замерам; автономный график не настроен.

## EN
Warm baseline on 3 Dec: five recall answers matched sources; 65 applicable technical tests passed, five Windows-only tests skipped; multilingual temporary fixture and archive roundtrip passed; read-only status confirmed. No live recall scope, isolated startup, separate answer-quality battery, voice translation validation, or comparable previous day. 40 confirmed points before journal readback, 45 after a successful independent readback; coverage is equal to those weights, not memory completeness. No background schedule or live DB modifications.

## 简体中文
12月3日当前会话基线：五个记忆问题均与来源一致，65项适用技术测试通过，5项仅限 Windows 的测试跳过。临时多语种数据、归档往返验证通过，确认只读状态。尚未确认真实记忆查询范围、独立启动、回答质量测试、语音翻译或可比历史数据。日志复核前40分，成功复核后45分；覆盖率不是全部记忆加载比例。无后台计划，未修改工作数据库。
