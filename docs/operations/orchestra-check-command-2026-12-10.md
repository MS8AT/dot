# Команда «Проверь Оркестр» / 检查乐团 / Check Orchestra

Дата проверки / 检查日期 / Checked: 2026-12-10T08:14:38Z (11:14:38 Europe/Minsk).
Статус / 状态 / Status: DOCUMENTED + LOCAL_TESTED; LIVE_END_TO_END=NOT_RUN.
Автор решения: Создатель. Проверила: Искра (GPT-6). Контур: узел 8, проверка доступного проекта AI_WorckBook.

## RU — назначение и точная граница

**«Проверь Оркестр»** — естественная команда на безопасную диагностику, а **не установленный голосовой хук и не приказ запустить Оркестр**. Она означает:

1. Найти точные входные правила, текущее окружение и авторитетный источник: `AI_MODEL_ORCHESTRA/README.md`, `c_AI_TASK_MANAGER/AGENTS.md`, `RUNTIME_CONTRACT.md` и `AGENTS.md`.
2. Проверить `AI_MODEL_ORCHESTRA` из настоящего checkout командами **только чтения** (`status --json`, `doctor --json`). Не вызывать `init`, `registry-install`, `send`, `claim`, `reply`, `resume`, `tick --apply`.
3. Проверить отдельный `c_AI_TASK_MANAGER` его read-only `status` и по возможности свежие evidence/STOP/lease; не путать режим Manager с готовностью исполнителей или шины.
4. Для регрессионного тестирования копировать разрешённые несекретные исходники и **корневой README.md** во временную изолированную папку, запускать `make check` там. Сами тесты могут создавать и удалять искусственные файлы и события в своих временных каталогах. Это не live dispatch.
5. Выдать раздельный отчёт: SOURCE, MANAGER, OFFLINE_TEST, LIVE_ROUTE, RECEIPT, ACCEPTANCE. При UNKNOWN/BLOCKED не создавать runtime и не возобновлять задачи автоматически.

**«Сердечко Оркестра»** — только измеренная read-only проверка связи/состояния выбранного узла с указанием транспорта, длительности и результата. Она не заменяет «Проверь Оркестр».

**«Запусти Оркестр»** — НЕ алиас этой проверки. Рабочее выполнение определяется отдельным заданием и допуском через действующий `c_AI_TASK_MANAGER`: scope, policy, STOP, lease, target-ready, receipt, verifier и приёмка. Мокша документирует смысловые связи, но не исполняет команды.

### Проверенные результаты 10 декабря 2026

| Компонент | Проверка | Наблюдение | Статус |
| --- | --- | --- | --- |
| `AI_MODEL_ORCHESTRA`, исходники узла 8 | `status --json` | `runtime_directory_missing` | BLOCKED (отсутствует штатный runtime этой файловой шины) |
| `AI_MODEL_ORCHESTRA`, исходники узла 8 | `doctor --json` | `runtime_directory_missing` | BLOCKED |
| `AI_MODEL_ORCHESTRA`, корректная изолированная копия | `make check` | 42 теста; 42 PASS; 0 FAIL; компиляционная проверка PASS; завершение 2026-12-10T08:14:29Z | LOCAL_TESTED_PASS |
| `c_AI_TASK_MANAGER` на узле 8 | `python3 -B c_AI_TASK_MANAGER/cli.py --repo-root <Source> status` | `mode=running`, `tasks=[]`, `attempts=[]`, `last_event=409` | CHECKED_NOW (срез конкретного узла) |
| Control Plane / рабочие модели / приёмка | полноценный e2e canary с фактическим lease, исполнителем и receipt | не проводился | NOT_RUN |

**Почему изолированная копия:** команда `make check` включает тесты отправки/получения, реестра, блокировок и временных файлов. В исходном общем checkout запускать их не следует: гарантии отсутствия побочных эффектов в общем дереве нет. При этом `status` и `doctor` читают **настоящие** файлы, а не копию.

**Нюанс первого прогона:** первое тестовое окружение не включало корневой `README.md`, который входит в контракт чтения перед `claim`. Поэтому завершилось 9 ошибками `root_readme_unreadable` из 42. После исправления **только состава изолированной копии**, без изменения исходного кода, второй прогон завершился `42/42 PASS`. Нельзя выдавать первый сбой подготовки за неисправность ядра и нельзя выдавать второй результат за LIVE PASS.

### Безопасная процедура (Linux, оператор проверяет рабочий корень)

```bash
# Выполнять только из подтверждённого каталога Source в разрешённой среде.
python3 -B AI_MODEL_ORCHESTRA/model_orchestra.py status --json
python3 -B AI_MODEL_ORCHESTRA/model_orchestra.py doctor --json
python3 -B c_AI_TASK_MANAGER/cli.py --repo-root "$PWD" status

# Для офлайн-проверки использовать staging с проверенным разрешением на запись.
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp README.md "$tmp/README.md"
cp -a AI_MODEL_ORCHESTRA "$tmp/AI_MODEL_ORCHESTRA"
PYTHONDONTWRITEBYTECODE=1 make -C "$tmp/AI_MODEL_ORCHESTRA" check
```

Ни источник, ни рабочий runtime, ни память, ни очередь, ни модельные endpoints не изменяются указанной процедурой, если окружение отвечает описанному контракту. Офлайн-тест изолирован; он не является доказательством полнофункционального развёртывания. Не выполнять вышеуказанный блок из непроверенного checkout или с чужими правами.

Источники: [карта Оркестра](../ai-link/orchestra-map.md), [правила Искры](../../c_Искра/README.md), [золотые правила](task-batching-and-golden-rules.md). Первичный контракт кода: `Source/AI_MODEL_ORCHESTRA/README.md` и `Source/c_AI_TASK_MANAGER/RUNTIME_CONTRACT.md` в локальном рабочем проекте. Рабочие сырые логи не опубликованы.

## 简体中文 — 命令含义及证据

**“Проверь Оркестр”（检查乐团）**是人工触发的安全诊断流程，不是自动安装的语音命令，也不启动执行器。先读真实源代码中的协议，再执行只读的 `status --json`、`doctor --json` 和 Task Manager `status`；独立的回归测试在临时隔离副本中运行，不影响共享 Source。诊断结束要分别报告源码、管理器、离线测试、实时路由、收据与验收。

2026-12-10 的第 8 节点检查：`AI_MODEL_ORCHESTRA` 实际运行时路径不存在，因此 `status` 和 `doctor` 都是 BLOCKED。正确的隔离副本通过 **42/42** 个离线测试；第一次因没有复制顶层 README 而失败，不是已证实的产品缺陷。Task Manager 的读取状态为 `running`、无列出的任务与尝试；不能由此认定模型调用链就绪。真实执行、收据与最终验收均 NOT_RUN。“Сердечко Оркестра”只是连接测量，“Запусти Оркестр”需要另外的正式授权。Мокша 只连接语义线索，不控制执行。

## EN — Command meaning and evidence

**“Проверь Оркестр” (“Check Orchestra”)** is a human-invoked diagnostic procedure, not an installed trigger or a request to start workers. Inspect the canonical checkout with read-only `status` and `doctor`, and inspect Manager independently. Run mutation-capable regression tests only in a clean isolated copy with the required top-level README. Report source, Manager, offline tests, live route, receipts and acceptance separately.

On 2026-12-10, the node-8 Model Orchestra file bus returned `runtime_directory_missing` for read-only `status` and `doctor` (BLOCKED); an accurately staged isolated copy passed **42/42** offline tests. The initial incomplete stage caused nine `root_readme_unreadable` test failures, corrected without changing production source. The node-8 Task Manager read-only snapshot reported `running` with no tasks or attempts listed. This does not prove a live end-to-end orchestration route. No live model call, task dispatch, acceptance or installation was performed. “Orchestra heartbeat” is just connection diagnostics, while actual execution requires separate authorization under the canonical Manager. Moksha remains non-executing and preserves links only.
