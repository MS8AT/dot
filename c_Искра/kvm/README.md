# Мастерская Искорок · 火花工坊 · Spark Workshop

**RU** Учебная веб-панель КВМ с двумя ролями. Дед Мороз и Снегурочка управляют одной палочкой внутри картинки. При нажатии появляется одна снежинка, при прокрутке летят семь. Рабочий стол, клавиатура и системная мышь остаются у человека.

**中文** 本地 KVM 练习面板提供两个角色。严寒老人和雪姑娘在画面内轮流使用一根魔杖。点击出现一片雪花，滚动时七片雪花沿滚动方向飞舞。桌面、键盘和系统鼠标始终由用户控制。

**EN** A local KVM training panel with two roles. Father Frost and the Snow Maiden take turns using a wand inside the illustration. Press for one snowflake or scroll for seven moving in the scroll direction. The desktop, keyboard and system mouse stay under human control.

## Запуск · 启动 · Start

**RU** Нужен Python 3.10 или новее. В Windows откройте `Start.cmd` или выполните команду ниже из папки панели. Панель слушает только [этот компьютер](http://127.0.0.1:18777/). Язык интерфейса — русский. Кнопка «Показать вдвоём» запускает короткий сценарий без внешней модели. Дед Мороз нажимает и сдвигает строку с 11 на 12, затем Снегурочка возвращает строку 11 и отдаёт ход вам.

**中文** 需要 Python 3.10 或更高版本。Windows 用户可打开 `Start.cmd`，也可在面板目录运行以下命令。仅监听[本机](http://127.0.0.1:18777/)。界面使用俄语。点击 «Показать вдвоём» 可运行无需外部模型的演示。严寒老人点击后从第 11 行滚到第 12 行，雪姑娘回到第 11 行并交还控制权。

**EN** Requires Python 3.10 or newer. Open `Start.cmd` on Windows or run the command below from this directory. The panel listens only on [this computer](http://127.0.0.1:18777/). The interface is in Russian. Select «Показать вдвоём» for a scripted demonstration without an external model. Father Frost clicks and scrolls from row 11 to 12, then the Snow Maiden returns to row 11 and hands control back to you.

```sh
python -IBX utf8 panel.py
```

## Передача хода · 交接 · Handoff

**RU** Для двух внешних агентов запустите два процесса MCP stdio из этой папки после старта панели. Команды запуска приведены ниже. Подключите к каждому агенту только его процесс. Сначала нажмите на портрет. Агент вызывает `winter_status`, сверяет `state.owner` и передаёт полученный `state.turn` в поле `turn` каждого действия. После отказа сначала заново оцените состояние. При перезапуске панели перезапустите оба клиента.

**中文** 启动面板后，在此目录按以下命令启动两个 MCP stdio 进程，分别连接到对应的智能体。先点击角色头像。智能体调用 `winter_status`，检查 `state.owner`，并在每次操作的 `turn` 字段传入该次决策使用的 `state.turn`。若操作被拒绝，请先重新检查状态。面板重启后请重启两个客户端。

**EN** After starting the panel, run two MCP stdio processes from this directory with the commands below. Connect each external agent to its own process only. First select a portrait. The agent calls `winter_status`, checks `state.owner` and supplies the observed `state.turn` as `turn` for every action based on that observation. Reassess after rejection. Restart both clients when the panel restarts.

```sh
python -IBX utf8 agent.py moroz
python -IBX utf8 agent.py sneg
```

| MCP | RU | 中文 | EN |
|---|---|---|---|
| winter_status | Состояние и ход | 查看状态和轮次 | Read state and turn |
| winter_move | x, y от 0 до 100 % | x、y 各为 0 到 100 的整数百分比 | x, y as whole percentages from 0 to 100 |
| winter_press | Одна снежинка | 一片雪花 | One snowflake |
| winter_scroll | direction равен up или down | direction 为 up 或 down | direction is up or down |
| winter_pass | Передать другому агенту | 交给另一位智能体 | Pass to the other agent |
| winter_release | Вернуть человеку | 交还给用户 | Return to the user |

**RU** «Стоп» или Esc останавливает поле. Для возобновления есть отдельная кнопка «Продолжить». Ход истекает за 60 секунд или после 5 секунд без связи с панелью. Проверка выполняется перед следующей командой. Нажмите «Завершить сеанс», чтобы выключить сервер. Папка `local/` содержит временные данные доступа. Не копируйте её. Роли разделяют очередь, но процессы одного пользователя могут читать обе учётные записи. Используйте доверенные локальные программы.

**中文** «Стоп» 或 Esc 可暂停练习，单独的 «Продолжить» 按钮可恢复。控制权在 60 秒后或面板断开 5 秒后失效，在下一条指令前检查。点击 «Завершить сеанс» 可关闭服务器。请勿复制含临时凭据的 `local/`。角色分别排队，但同一系统用户下的进程可能读取两份凭据。请仅使用受信任的本地程序。

**EN** «Стоп» or Esc pauses the field. A separate «Продолжить» button resumes it. A turn expires after 60 seconds or 5 seconds without a panel heartbeat, checked before processing the next command. «Завершить сеанс» shuts down the server. Do not copy `local/`, which holds temporary credentials. The roles take turns, but processes under the same OS user can read both credentials. Use trusted local software.

## Проверка · 检查 · Checks

**RU** Изолированные тесты запускаются без сервера. Второй тест требует отдельного запущенного учебного сеанса на строке 11 с ходом человека. Тест нажимает, прокручивает и останавливает только учебное поле. Проверено с Python 3.12.

**中文** 第一条命令运行离线测试。第二条需要已启动的独立练习会话，开始时由用户控制，当前为第 11 行。测试只在练习区执行点击、滚动和暂停。已用 Python 3.12 验证。

**EN** The first command runs offline tests. The second requires a separate running training session with the human in control at row 11. It presses, scrolls and pauses only inside the field. Verified with Python 3.12.

```sh
python -IBX utf8 check.py
python -IBX utf8 dual_mcp.py .
```
