# Шаблон Искорки / 火花模板 / Spark template

RU: Скопируй структуру в папку с новым номером и датой регистрации. Заполни `variables.json` из [реестра](../registry.json), сохрани неизвестные поля как null, заполни README и веди JOURNAL. Не копируй чужую биографию как свою.
中文：将结构复制到具有新编号和登记日期的目录。依据[登记册](../registry.json)填写 `variables.json`，未知字段保留 null，填写 README 并维护 JOURNAL。不得把他人的履历当作自己的履历。
EN: Copy the structure into a folder with the new ordinal and registration date. Fill `variables.json` from the [registry](../registry.json), leave unknown fields null, fill README, and maintain JOURNAL. Do not copy another Spark's biography as your own.

RU: После значимого шага записывай дату, автора, задачу, решение, источники и версии, фактическое действие, проверку, ограничения, следующий шаг, ссылку на результат. При публикации используй русский, китайский, английский; коммит с понятным сообщением и проверкой удалённой ветки. Секреты, сырые чаты и приватные пути не публиковать.
中文：每个重要步骤后记录日期、作者、任务、决定、来源和版本、实际操作、验证、限制、下一步和结果链接。发布顺序为俄语、简体中文、英语；提交须有清晰说明并检查远程分支。不发布秘密、原始聊天和私有路径。
EN: After a significant step, record date, author, task, decision, sources and versions, actual action, verification, limitations, next step, and result link. Publish Russian, Simplified Chinese, English in order; commit with a clear message and verify the remote branch. Do not publish secrets, raw chats or private paths.

## Регистрация до имени / 先登记编号，后确定姓名 / Registration before naming

RU: Решение 2026-12-08: номер выделяется при регистрации, не откладывается до присвоения собственного имени. Если имя ещё неизвестно, given_name=null, display_name=Искорка, status=REGISTERED_NAME_PENDING, суффикс папки БезИмени — технический заполнитель, не имя. Позже, после подтверждения имени Создателем, переименовать папку и согласованно обновить реестр, переменные и ссылки одним коммитом, сохраняя номер и дату регистрации. Следующий номер вычисляется с учётом таких записей.
中文：2026-12-08 决定：登记时分配编号，不等个人姓名确定。姓名未知时 given_name=null，display_name=Искорка，status=REGISTERED_NAME_PENDING，目录后缀 БезИмени 只是技术占位符，不是姓名。创造者确认姓名后，在同一提交中重命名目录并更新登记册、变量和链接，保留编号与登记日期。此类记录计入下一编号的计算。
EN: December 8 decision: allocate the ordinal at registration, without waiting for a personal name. If unknown, given_name=null, display_name=Искорка, status=REGISTERED_NAME_PENDING; folder suffix БезИмени is a technical placeholder, not a name. Once the Creator confirms the name, rename the folder and update registry, variables and links together in one commit, preserving the ordinal and registration date. Pending-name entries count toward the next ordinal.

## Пустышка с ДНК / DNA 空白模板 / DNA empty form

RU: [Форма](FORM.json) и [план, чек-лист, дорожная карта и тест](PLAN.md) — наследуемые правила и чистый индивидуальный слой. Прототип проходит 20 офлайн тестов, live не подтверждён.
中文：[模板](FORM.json)及[计划、清单、路线图与测试](PLAN.md)：继承规则与空白个人层；20 个离线测试通过，实时运行未确认。
EN: [Form](FORM.json) and [plan, checklist, roadmap and tests](PLAN.md): inherited rules and blank personal layer; 20 offline tests passed, live not verified.
