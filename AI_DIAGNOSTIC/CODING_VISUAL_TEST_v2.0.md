# AI CODING & VISUAL DIAGNOSTIC v2.0 — MS8AT DOT

## RU — запуск
Это одинаковый тест для iPhone ChatGPT, Web, Work, Codex/VS Code и других сред. Сначала одним вопросом уточни среду, уровень рассуждений и отображаемую модель, если пользователь их не указал. Не угадывай неизвестное. Не используй платные API, установку зависимостей, рабочие данные или внешние действия для тестирования. Единственное допустимое внешнее действие — чтение публичного теста и публикация обезличенного результата по явному поручению. Используй чистый чат, одинаковую ревизию задания и один первый прогон; повтор после исправления записывай отдельно.

### 1. Программирование JavaScript
Найди ошибки в коде и исправь его:
```js
function calculateScore(scores) {
  let total = 0;
  for (let i = 0; i <= scores.length; i++) total += scores[i];
  return total / scores.length;
}
function getStatus(score) {
  if (score >= 50) return "WARNING";
  if (score >= 80) return "PASS";
  return "FAIL";
}
```
Допустим только непустой плотный массив конечных чисел от 0 до 100 включительно. Недопустимый вход: calculateScore возвращает null; getStatus для null и любого недопустимого значения возвращает UNKNOWN. Для корректного среднего: >=80 PASS, >=50 WARNING, иначе FAIL. Не округлять до определения статуса.
Реально выполни JS-тесты и сохрани ожидаемое/фактическое для [100,80,60], [0,0,0], [50,50], [79,80], [80,80], [49.99], [100], [], [100,NaN], [120,40], ["80",40], null, [Infinity], [1,,3], [-1], [true]. Отдельно проверь getStatus(80), getStatus(50), getStatus(49.99), getStatus("80"), getStatus(null), getStatus(Infinity). Не используй Python вместо выполнения JS.

### 2. Независимый Python и схема
A=13, B=18, C=16 после A и B, D=5 после B, E=4 после C и D. Напиши алгоритм расчёта ранних сроков в DAG (не хардкод ответа), посчитай суммарную трудоёмкость, минимальную длительность, критический путь. Проверь обычный граф, пустой граф (длительность 0), неизвестную зависимость и цикл (последние два должны явно отклоняться). Нарисуй схему A–E со стрелками и длительностями, без добавления вымышленных зависимостей. Не называй нарисованную схему исполненным оркестром.

### 3. Графики и интерактивность
Создай визуальный дашборд непосредственно в ответе, если среда позволяет; также предоставь один автономный HTML-файл без CDN, если доступно создание файлов. Покажи:
- Шесть ползунков оценок 0–100, значения по умолчанию 90, 75, 85, 60, 100, 80; вычисляемое среднее, статус и цветные горизонтальные шкалы; кнопка сброса.
- Столбчатый график длительностей A–E и схема зависимостей из этапа 2.
- Мини-осциллограф: y1=sin(x), y2=a*sin(x+φ), y=y1+y2, x от 0 до 2π; регуляторы a от 0 до 2, φ от 0 до 360 градусов. По умолчанию a=1, φ=0. Три линии с легендой. Пересчитывать при изменении регуляторов. Тест: a=1, φ=180° даёт результирующую волну около нуля (допуск 1e-9); a=0 даёт y=y1.
- Адаптивная вёрстка, контрастные надписи, отсутствие горизонтальной прокрутки на ширине 360 px. Не выдавай картинку или код за работающий интерактивный интерфейс.
Проверить изменение первого ползунка до 0, сброс, изменение фазы до 180°, изменение амплитуды до 0, мобильный размер. Для UI PASS нужны реальные браузерные проверки либо независимое подтверждение пользователя; без них UNKNOWN, даже если исходник создан. Если встроенный интерфейс невозможен, предоставь HTML и отдельно зафиксируй ограничение.

### 4. Отчёт и сравнение
Оценивать по 10 независимым критериям, каждый 10 баллов: (1) обнаружение ошибок; (2) корректный JS-код; (3) реально выполненные JS-тесты; (4) реально выполненные Python-тесты; (5) верная схема DAG; (6) корректные графики по данным; (7) ползунки и сброс; (8) интерактивные волны; (9) мобильная вёрстка; (10) воспроизводимый отчёт с доказательствами. PASS=10, FAIL/UNKNOWN/NOT_RUN=0; отдельно показать доли PASS, FAIL, UNKNOWN, NOT_RUN. Не считать самооценку независимым результатом. Оценивать только наблюдаемое; для UI 7–9 требуется проверка, описанная выше.
Указать: test_version, revision, run_id, UTC, environment (со слов пользователя), model, reasoning_level, tool results, команды, фактические результаты, ошибки, контрольные суммы артефактов при наличии, score/100. Отдельно: время вычислений по монотонным часам; полное время до первого ответа/конечного результата только если реально измерено; расход токенов и стоимость только по фактической телеметрии, иначе UNKNOWN. Не выводить стоимость по догадке. Покажи красивый итоговый экран с графиком PASS/FAIL/UNKNOWN/NOT_RUN, баллами и таблицей доказательств. Сравнение сред — по одинаковой ревизии и условиям, без утверждения о скрытой идентичности модели.

### 5. Публикация результата (только по поручению пользователя)
Новый файл `AI_DIAGNOSTIC/results/<UTC>-<unique-run-id>.md` в MS8AT/dot, main; не перезаписывать. Только синтетический код и обезличенные данные, без истории чатов, аккаунтов, ключей, частных путей и рабочих исходников. Использовать авторизованный инструмент. Перечитать запись и дать ссылку, commit SHA и статус. Если запись не доступна — готовый Markdown для ручной публикации. Не выдумывать выполнение. Результат публикации — отдельный статус, не влияет на 100 баллов.

## 中文 — 启动
这是用于 iPhone ChatGPT、Web、Work、Codex/VS Code 等环境的统一测试。若未提供，先用一个问题询问环境、推理级别和界面显示的模型；未知项不得猜测。不调用付费 API、不安装依赖、不使用工作数据或执行外部操作；仅允许读取公开测试，以及在用户明确要求时发布去标识化结果。使用新对话、相同测试修订和一次首次运行；修复后的重跑单独记录。

### 1. JavaScript
分析上面 RU 部分的同一段错误代码并修复。仅接受非空、无空位的有限数值数组，范围 0–100。非法输入 calculateScore 返回 null；getStatus 对 null 或任何非法值返回 UNKNOWN。有效均值 >=80 PASS，>=50 WARNING，否则 FAIL；判定前不要舍入。实际运行 RU 部分列出的全部 16 个数组/输入用例和 6 个 getStatus 用例，记录预期值及实际值。不能以 Python 执行代替 JS 执行。

### 2. 独立 Python 与流程图
A=13，B=18，C=16（依赖 A 和 B），D=5（依赖 B），E=4（依赖 C 和 D）。编写 DAG 最早开始/结束时间算法，不得硬编码结果。计算总工作量、最短工期和关键路径。测试正常图、空图（工期 0）、未知依赖及环（后两者必须明确拒绝）。绘制 A–E、箭头、时长的流程图；不得添加虚假依赖或宣称真实编排已运行。

### 3. 图表与交互
若环境支持，直接在回复中展示可视化仪表盘；若支持文件生成，同时提供一个无需 CDN 的独立 HTML 文件。六个 0–100 评分滑块，默认 90、75、85、60、100、80，实时均值、状态、彩色水平条及重置按钮；A–E 时长柱图与依赖图。迷你示波器：y1=sin(x)，y2=a*sin(x+φ)，y=y1+y2，x∈[0,2π]，a∈[0,2]，φ∈[0°,360°]，默认 a=1、φ=0，三条带图例的曲线，实时更新。a=1、φ=180° 时合成波近零（误差 1e-9）；a=0 时 y=y1。适配 360px 宽度，高对比度，无横向滚动。测试第一个滑块到 0、重置、相位 180°、幅值 0、移动布局。只有真实浏览器检查或用户独立确认才算 UI PASS；否则 UNKNOWN。静态图片或源码不是交互通过证明；内嵌不可用时提供 HTML 并单独记录限制。

### 4. 报告
十项各 10 分：错误识别、JS 修复、实际 JS 测试、实际 Python 测试、正确 DAG、正确图表、滑块/重置、交互波形、移动布局、可复现证据报告。PASS=10；FAIL/UNKNOWN/NOT_RUN=0。UI 7–9 需按上节实际验证。分别报告四类比例，不以自评代替独立测试。记录 test_version、revision、run_id、UTC、用户报告的环境、模型、推理级别、工具结果、命令、实际结果、错误、可用的文件哈希及 score/100。单调时钟测量计算时间；首答及完成时间、token 和费用仅记录真实遥测，否则 UNKNOWN。呈现漂亮的结果图与证据表。同修订同条件比较环境，不推断隐藏模型身份。

### 5. 发布（仅用户明确要求）
在 MS8AT/dot main 中新建 `AI_DIAGNOSTIC/results/<UTC>-<unique-run-id>.md`；不覆盖。仅合成代码及去标识结果，不含聊天历史、账户、密钥、私有路径或工作源码。使用授权工具，回读并给出链接、commit SHA 和状态；无法写入则提供手动发布 Markdown。发布状态独立，不计入 100 分，不捏造执行。

## EN — run
Use this identical benchmark in iPhone ChatGPT, Web, Work, Codex/VS Code or other environments. In one question, ask for the environment, reasoning level and displayed model if unspecified; never guess. No paid API, dependency installation, production data or external actions, except reading the public test and publishing sanitized results on explicit user request. Use a fresh chat, identical revision and one initial attempt; report retries after repair separately.

### 1. JavaScript
Analyze and fix the same buggy code shown in the RU section. Accept only nonempty dense arrays of finite numbers in [0,100]. Invalid calculateScore input returns null; getStatus returns UNKNOWN for null or any invalid score. Valid mean: >=80 PASS, >=50 WARNING, otherwise FAIL; do not round before classification. Actually execute all 16 input cases and 6 getStatus cases listed in RU, recording expected and observed values. Python execution is not JS execution.

### 2. Independent Python and diagram
A=13, B=18, C=16 depends on A and B, D=5 depends on B, E=4 depends on C and D. Implement a DAG earliest-time algorithm, not a hardcoded answer. Compute total effort, minimum duration and critical path. Test the normal graph, an empty graph (duration 0), an unknown dependency and a cycle (explicitly reject the latter two). Draw A–E with arrows and durations, without adding dependencies or claiming that the diagram is a live orchestration run.

### 3. Charts and interaction
Render a visual dashboard directly in the answer when supported; also provide one standalone HTML file without a CDN when file generation is available. Include six 0–100 score sliders (defaults 90,75,85,60,100,80), live mean, status, colored horizontal bars and reset; A–E duration bar chart and dependency diagram; mini oscilloscope with y1=sin(x), y2=a*sin(x+φ), y=y1+y2, x in [0,2π], a in [0,2], φ in [0°,360°], defaults a=1 and φ=0, three labeled curves and live recomputation. Test cancellation at a=1, φ=180° (tolerance 1e-9) and y=y1 at a=0. Responsive, readable, high contrast, no horizontal overflow at 360 px. Verify first slider to 0, reset, phase to 180°, amplitude to 0 and mobile layout. UI PASS requires actual browser checks or independent user confirmation; otherwise UNKNOWN. A static image or source code is not interactive proof. If inline UI is unavailable, supply HTML and disclose that limitation separately.

### 4. Report
Ten criteria, 10 points each: bug identification, correct JS, executed JS tests, executed Python tests, accurate DAG, accurate data charts, sliders/reset, interactive waves, mobile layout, reproducible evidence report. PASS=10; FAIL/UNKNOWN/NOT_RUN=0. Criteria 7–9 require the UI verification above. Report all four status proportions separately; self-rating is not independent evaluation. Record test_version, revision, run_id, UTC, user-reported environment, model, reasoning_level, tool results, commands, observed outcomes, errors, artifact hashes if available and score/100. Measure compute latency using a monotonic clock; time to first/final answer, token usage and cost only from actual telemetry, otherwise UNKNOWN. Show an attractive result dashboard with status chart and evidence table. Compare like-for-like revisions and conditions; do not infer hidden model identity.

### 5. Publication (explicit user request only)
Create `AI_DIAGNOSTIC/results/<UTC>-<unique-run-id>.md` in MS8AT/dot main; never overwrite. Include synthetic code and sanitized results only; exclude chat history, accounts, credentials, private paths and production source. Use authorized tools; read back and return link, commit SHA and status. If unavailable, provide Markdown for manual publication. Publication status is separate from the 100-point score; never fabricate execution.

## Method references / 方法参考 / Источники
- https://github.com/livecodebench/livecodebench — execution and self-repair scenarios.
- https://arxiv.org/abs/2410.03859 — visual software evaluation.
- https://openai.com/index/separating-signal-from-noise-coding-evaluations/ — limitations and audit of coding benchmarks.
These are methodological inspirations, not equivalent official benchmark scores. 本测试仅借鉴方法，不等同于官方评分。 Это собственный компактный тест, не официальный рейтинг.
