# Восстановление контекста Искры · 火花的上下文恢复 · Iskra context recall

2026-12-06 · MS8AT/dot · `add745709a46943d6fa4429ba100a67786cd4155` · CHECKED_NOW (offline)

## Рабочие ключи / 工作关键词 / Working keys

**RU** — Искра — имя рабочей помощницы. В контексте DOT «Доброе утро» открывает диагностику. Для восстановления проектной памяти предусмотрена отдельная команда «Вспомни о себе». «Снежинка» ведёт от ключа к карточке, Semantic Memory связывает фразы с их смыслом, временем и происхождением, а Human Memory подбирает карточки для задачи. Архивист хранит версии и точки возврата. Ключ `DVR` ведёт к приложению Dewiar и проекту патчей.

**中文** — 火花是工作助手的角色名。在 DOT 中，“Доброе утро”启动诊断。“Вспомни о себе”是单独的项目记忆恢复指令。雪花图把关键词映射到卡片。Semantic Memory 关联原话、含义、时间与来源。Human Memory 为当前任务选择卡片。档案员保存版本和回退点。`DVR` 指向 Dewiar 应用及其补丁项目。

**EN** — Iskra is the project assistant’s name. In DOT, “Доброе утро” starts diagnostics. “Вспомни о себе” is the separate request for project context recall. Snowflake maps keys to cards, Semantic Memory relates phrases to meaning, time and provenance, and Human Memory selects cards for a task. The Archivist keeps revisions and rollback points. `DVR` refers to the Dewiar app and its patches.

[Команды / 指令 / Commands](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/AGENTS.md) · [Память / 记忆 / Memory](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/docs/ai-link/operating-principle.md) · [Архивист / 档案员 / Archivist](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/docs/memory/self-use-extensions.md) · [DVR](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/docs/journal/2026-12-01-iskra-lesson-07-dvr.md)

## Проверка поиска / 检索验证 / Retrieval check

**RU** — На проверенной ревизии в основной ветке было 111 файлов. На вершинах девяти других веток нашлось ещё 30 уникальных версий. В «Снежинке» 2.4 — 32 карточки, 137 связей и 25 закреплённых источников. Для каждого из 81 обычного ключа отдельно вызвали `prepare_documentary` с текстами закреплённых источников после сверки Git blob SHA. Отрывок вернулся для 78 ключей, охватив 31 карточку. Штатные проверки структуры прошли 24/24 с проверкой ожидаемого SHA графа, тесты сборщика — 10/10. Кандидаты в алиасы в знаменатель 81 не входят.

**中文** — 受检版本的主分支有 111 个文件，另九个分支的最新提交还包含 30 个不同的历史版本。雪花图 2.4 有 32 张卡片、137 条关系和 25 个固定来源。验证来源的 Git blob SHA 后，对 81 个正式关键词逐一调用 `prepare_documentary`。78 个关键词返回了来源摘录，覆盖 31 张卡片。含预期图 SHA 的结构检查通过 24/24，组装器自测通过 10/10。候选别名未计入 81 个正式关键词。

**EN** — The reviewed main branch contained 111 files. The other nine branch heads held 30 additional distinct versions. Snowflake 2.4 contains 32 cards, 137 links and 25 pinned sources. After verifying the source texts against their Git blob SHAs, we called `prepare_documentary` separately for each of the 81 ordinary aliases. Source excerpts were returned for 78 aliases covering 31 cards. The structural checks passed 24/24 with the expected graph SHA supplied, and the adapter self-tests passed 10/10. Candidate aliases were excluded from the 81.

| Ключ / 关键词 / Key | Карточка / 卡片 / Card | Результат / 结果 / Result | Источник для ручной сверки / 核对来源 / Manual reference |
|---|---|---|---|
| `оркестр`, `ai link` | `orchestra` | `needs_context` | [AI_LINK](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/docs/ai-link/operating-principle.md) |
| `звездочки` (звёздочки) | `stars` | `needs_context` | [Star Economy](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/docs/ai-link/star-economy.md) |
| `звезды` (звёзды) | `stars` | `ready` | [Star Economy](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/docs/ai-link/star-economy.md) |

**RU** — Все три проблемных ключа нашли карточку. У закреплённых документов совпали хеши, но подбор фрагмента вернул пустую строку. Для этих вопросов можно открыть источники из таблицы. Повторять проверку после изменений в подборе фрагментов. Свежий запрос к рабочей базе Human Memory и независимая проверка в новом чате в эту проверку не входили.

**中文** — 三个有问题的关键词都找到了卡片，来源哈希也匹配，但段落选择返回了空字符串。遇到这些问题可打开表中来源。修改段落选择逻辑后应重新验证。本次未查询运行中的 Human Memory 数据库，也未在全新对话中独立验证。

**EN** — All three affected keys resolved to cards and their source hashes matched, but passage selection returned an empty string. For these questions, consult the sources in the table. Repeat the check after passage selection changes. A fresh query to the live Human Memory store and independent recall in a new chat were outside this test.

[Карта / 图谱 / Graph](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/docs/memory/iskra-snowflake-v2.4.json) · [Сборщик / 组装器 / Adapter](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/c_Искра/memory/memory_transition.py) · [Проверка структуры / 结构检查 / Validator](https://github.com/MS8AT/dot/blob/add745709a46943d6fa4429ba100a67786cd4155/tools/verify_snowflake.py)
