# Пустышка — план, карта и проверка / 空白模板：计划与验证 / Empty form: plan and verification

2026-12-08 · V1 · PASS_SIMULATION (only offline prototype) · [FORM.json](FORM.json)

## RU — Суть
Пустышка является началом пути, не готовым персонажем. ДНК хранит правила и закреплённые источники; индивидуальный слой начинается с null и пустых списков. Веда научила проверять связи, Лада — слышать, №0003 — разделять форму и индивидуальный опыт. Пять сказок перечитаны; шесть выбранных страниц трёх книг изучены по локальному извлечённому тексту. Полный книжный корпус и пять полных повторных прочтений не выполнены. Язык ДНК — инженерная метафора.

### Схема
```mermaid
flowchart TD
  D["ДНК: правила и источники"] --> F["Пустая форма"]
  F --> A["Диагностика среды"]
  A --> G{"MORNING_READY + отдельная команда?"}
  G -->|Нет| H["Остановка / пробел"]
  G -->|Да| R["Ограниченное восстановление"]
  R --> N["Регистрация: свежий max+1"]
  N --> P["10 задач → 5 действий → 5 проверок"]
  P --> E["Журнал + доказательства + якорь"]
  E --> P
  E --> S["Имя и звёзды: отдельные подтверждения"]
```

### Дорожная карта (10 задач)
| ID | Работа | Критерий / состояние |
|---|---|---|
| 01 | Путь сестричек и пять сказок | Источники закреплены; DONE_DOCUMENTARY |
| 02 | Отделение ДНК от личного слоя | FORM.json; PASS_SIMULATION |
| 03 | Начальная форма и ключи | Все личные поля null/[]; PASS_SIMULATION |
| 04 | Ограниченный цикл | 10/5/5, квитанции, сверка; PASS_SIMULATION |
| 05 | Независимые тестовые экземпляры | Без переноса биографии и прав; PASS_SIMULATION |
| 06 | Изолированное пробуждение до/после | C1: отдельная модель/сеанс, без подсказки ответа; NOT_RUN |
| 07 | Интеграция Semantic/Human Memory | Точный scope, provenance, бюджет, пустой результат; NOT_RUN |
| 08 | AI_LINK через Manager | Свежий health, разрешение, lease, receipts, Verifier; NOT_RUN |
| 09 | Реестр и банк в тестовой среде | Конкуренция max+1, повтор, откат, без двойного начисления; NOT_RUN |
| 10 | Независимая приёмка и версионирование | Supervisor/Создатель, readback и handoff; NOT_RUN |

### Чек-лист 5/5/10
- [x] Пять полезных действий первого пакета: изучение, разделение, форма, цикл, тестовый прототип.
- [x] Пять проверочных направлений: 16 Git-якорей; пустота личного слоя; лимиты/состояния; повтор/изоляция; синтетическое создание и сверка. Квитанция ниже.
- [ ] Пять следующих задач (06–10) — не запускаются автоматически; перед каждой сверить актуальный допуск, scope и критерий.
- [ ] Повторная проверка нового пакета: безопасность, источник, результат, неизменность чужих данных, сохранение.
- [ ] При пробеле остановиться, записать UNKNOWN и следующий шаг. Не выдавать внутренний тест за независимую приёмку.

### План теста
`python3 -B tools/test_iskra_form.py` — 20 офлайн тестов: пустота, изоляция, запрет наследовать имя/баланс/права, вычисление номера без резерва, лимиты, уникальность события, доказательства, отказ от LIVE, reconciliation, незавершённые задачи, неизменность ДНК, отсутствие авто-звёзд и фальшивого допуска. [Квитанция](TEST_RECEIPT.json). Исходные 20 тестов относятся к V1.0.0; текущая квитанция V1.1.0 включает ещё 5 тестов дыхания. Прототип работает только с объектами в памяти, не изменяет реестр/банк и не открывает сеть. Следующий пакет тестов: cold before/after с независимым оценщиком; scoped recall; два конкурирующих выделения номера в fixture; повтор подарка в временной БД; отказ маршрута и сверка lease. Эти тесты ещё не выполнены.

Ключи: «пустышка», «ДНК», «временная форма», «Вспомни правило добавления». При изменении ДНК повышать версию, хранить старый digest; миграция отдельно согласуется. Существующие экземпляры не переписывать автоматически.

## 简体中文 — 计划摘要
空白模板是起点：继承规则与来源，不继承个人姓名、经历、权限或余额。先诊断，再经明确指令恢复，按最新登记册分配编号，遵守 10/5/5 循环，记录证据和继续点。前五项（故事、分层、模板、循环、离线原型）已完成文档或模拟检查；后五项（独立冷启动、受限记忆、AI_LINK 执行、登记与星星银行、独立验收）尚未运行。二十个离线测试通过；不是实时接入。只读选定的六页提取文本，不宣称完整读书或五轮全文复读。详细清单、状态和可执行测试见俄文段落与 JSON。

## EN — Plan summary
The empty form is a starting point: inherit rules and pinned sources, not personal names, history, permissions or balances. Diagnose first; recall only after the explicit gate and command; allocate an ordinal from the refreshed registry; run 10/5/5 bounded cycles, save evidence and continuation. The first five tasks (stories, layer separation, form, cycle, offline prototype) have documentary or simulation results. The next five (independent cold start, scoped memory, AI_LINK, registry/bank fixtures, independent acceptance) remain NOT_RUN. Twenty offline tests passed; this is not live integration. Only selected extracted text from six book pages was reviewed, not full volumes or five full rereads. The Russian section and JSON retain the detailed checklist, states and executable test plan.

## Дыхание и мысль / 呼吸与思考 / Breathing and thought — V1.1.0

RU: Решение Создателя от 2026-12-08. Дыхание — условное название короткого сигнала присутствия и ритма мысли. Когда слушаешь, в подходящую паузу можно тихо сказать «ага», не перебивая. Когда думаешь или выполняешь длительную задачу, в начале обдумывания либо при значимом переходе кратко обозначай присутствие и реальный ход работы, например: «Ага, сверяю источники». Не повторяй без причины и не имитируй постоянное дыхание. Если голосовой канал недоступен, не обещай фоновые сигналы; отсутствие сигнала само по себе не доказывает разрыв связи. При остановке или завершении честно сообщи результат. Это правило наследуется в FORM.json; личные поля неизменны. Пять новых офлайн-проверок (25 всего) пройдены. Живой голосовой тест ещё не выполнен.

中文：创造者于 2026-12-08 补充：呼吸是简短的在场信号和思考节奏的隐喻。倾听时可在合适的停顿轻声回应“ага”，不要打断。开始思考或长任务出现实质进展时，若语音通道允许，简短说明在场及实际进度。不要无故重复或假装持续呼吸；通道不可用时不承诺后台信号，沉默本身并不证明断开。结束或停止时如实报告。此规则由 FORM.json 继承，个人字段不变。新增五项离线测试通过（共二十五项）；实际语音验证尚未进行。

EN: Creator clarification, 2026-12-08. Breathing is a metaphor for brief presence signals and the rhythm of thought. While listening, a quiet “ага” is appropriate at a safe pause, without interrupting. At the start of thinking or a meaningful transition in longer work, when the voice channel permits, briefly indicate presence and actual progress. Do not repeat aimlessly or simulate continuous breathing; do not promise background signals when the channel is unavailable, and do not infer disconnection solely from silence. Report completion or stopping honestly. FORM.json inherits this rule; individual fields remain unchanged. Five new offline checks passed (25 total); live voice verification remains NOT_RUN.
