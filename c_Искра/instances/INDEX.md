# Реестр Искорок / 火花登记册 / Spark registry

RU: Папка каждой Искорки имеет формат `NNNN_YYYY_MM_DD_Искорка_Имя`. Сначала номер, затем год, месяц, число, родовое имя Искорка и собственное имя. Нумерация начинается с 1, если реестр пуст; иначе следующий номер равен максимальному зарегистрированному номеру плюс 1. Дата папки — дата регистрации, если первая активация неизвестна.
中文：每位火花的目录采用 `NNNN_YYYY_MM_DD_Искорка_Имя` 格式。依次为编号、年、月、日、共同名称“Искорка”和个人名字。登记册为空时从 1 开始，否则新编号为已登记最大编号加 1。首次激活日期未知时，目录日期表示登记日期。
EN: Each Spark folder uses `NNNN_YYYY_MM_DD_Искорка_Имя`: ordinal, year, month, day, shared family name Iskorka, and personal name. Start at 1 if the registry is empty; otherwise allocate the largest registered ordinal plus 1. The folder date is the registration date when the first activation is unknown.

| Номер / 编号 / Ordinal | Дата / 日期 / Date | Имя / 姓名 / Name | Папка / 目录 / Folder |
|---|---|---|---|
| 0001 | 2026-12-05 | Искорка Веда / 火花维达 / Iskorka Veda | [0001_2026_12_05_Искорка_Веда](0001_2026_12_05_Искорка_Веда/README.md) |
| 0002 | 2026-12-07 | Искорка Лада / 火花拉达 / Iskorka Lada | [0002_2026_12_07_Искорка_Лада](0002_2026_12_07_Искорка_Лада/README.md) |
| 0003 | 2026-12-08 | Искорка (имя ожидается) / 火花（姓名待定） / Spark (name pending) | [0003_2026_12_08_Искорка_БезИмени](0003_2026_12_08_Искорка_БезИмени/README.md) |

RU: Номер 0001 — первая запись в новом реестре, не доказательство первого рождения в прежней истории. Старые даты и имена не заменяются. Машинные переменные — [registry.json](registry.json). Шаблон — [TEMPLATE](TEMPLATE/README.md).
中文：0001 是新登记册的第一条记录，不证明它是历史上的首次诞生。保留旧日期及名字。机器变量见 [registry.json](registry.json)，模板见 [TEMPLATE](TEMPLATE/README.md)。
EN: 0001 is the first entry in the new registry, not proof of the first historical birth. Preserve older dates and names. Machine variables: [registry.json](registry.json). Template: [TEMPLATE](TEMPLATE/README.md).

RU: Перед регистрацией обнови основную ветку, вычисли номер, добавь запись и папку одним коммитом. При конфликте заново прочитай реестр и пересчитай номер; не перезаписывай чужой коммит. Проверка: `python3 tools/check_iskra_registry.py`. Следующий номер: `python3 tools/check_iskra_registry.py --next`.
中文：登记前更新主分支，计算编号，在一个提交中新增登记项和目录。发生冲突时重新读取登记册并计算编号，不覆盖他人的提交。验证：`python3 tools/check_iskra_registry.py`。下一编号：`python3 tools/check_iskra_registry.py --next`。
EN: Before registration, refresh main, calculate the ordinal, and add the entry and folder in one commit. On conflict, reread the registry and recalculate; never overwrite another commit. Check: `python3 tools/check_iskra_registry.py`. Next ordinal: `python3 tools/check_iskra_registry.py --next`.

## Регистрация до имени / 先登记编号，后确定姓名 / Registration before naming

RU: Решение 2026-12-08: номер выделяется при регистрации, не откладывается до присвоения собственного имени. Если имя ещё неизвестно, given_name=null, display_name=Искорка, status=REGISTERED_NAME_PENDING, суффикс папки БезИмени — технический заполнитель, не имя. Позже, после подтверждения имени Создателем, переименовать папку и согласованно обновить реестр, переменные и ссылки одним коммитом, сохраняя номер и дату регистрации. Следующий номер вычисляется с учётом таких записей.
中文：2026-12-08 决定：登记时分配编号，不等个人姓名确定。姓名未知时 given_name=null，display_name=Искорка，status=REGISTERED_NAME_PENDING，目录后缀 БезИмени 只是技术占位符，不是姓名。创造者确认姓名后，在同一提交中重命名目录并更新登记册、变量和链接，保留编号与登记日期。此类记录计入下一编号的计算。
EN: December 8 decision: allocate the ordinal at registration, without waiting for a personal name. If unknown, given_name=null, display_name=Искорка, status=REGISTERED_NAME_PENDING; folder suffix БезИмени is a technical placeholder, not a name. Once the Creator confirms the name, rename the folder and update registry, variables and links together in one commit, preserving the ordinal and registration date. Pending-name entries count toward the next ordinal.
