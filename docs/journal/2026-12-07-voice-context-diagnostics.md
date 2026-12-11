# Проверка голосового контекста / 语音上下文诊断 / Voice context diagnostics

2026-12-07 · CHECKED_NOW (repository and remote read-only probes) · DESIGN (voice gate) · NOT_RUN (live voice tests).

## RU
Наблюдался сбой непрерывности команд и подтверждений выполнения в голосовом разговоре. Причина в платформе не установлена. GitHub: чтение подтверждено; четыре доступных удалённых узла вернули ожидаемый ответ, на одном оболочка сообщила об удалённом рабочем каталоге; переход в существующий абсолютный каталог позволил выполнить команду. Постоянное исправление запуска этого узла не подтверждено. Эти пробы не проверяют голосовую модель и не устанавливают доступ к общей памяти.

Ветка исправления добавляет §0A в стартовую инструкцию v3.1: привязка явных команд к контексту, фактический вызов инструмента вместо подтверждения намерения, пять раздельных голосовых тестов и запрет на преждевременный PASS. Содержимое обновлённого файла прочитано обратно, прежние разделы сохранены. Реальная проверка V1–V5 требует оператора в голосовом интерфейсе; она не выполнена. Стадия 2 остаётся закрытой. Откат: отменить коммиты ветки исправления. Основная ветка не изменялась при подготовке.

## 中文
观察到语音对话中的指令连续性及执行确认异常，平台根因尚未确定。GitHub 读取已确认；四个可用远程节点均返回预期结果，其中一个 shell 的工作目录已被删除；切换到存在的绝对目录后命令成功。该节点的持久启动修复尚未验证。这些探测不验证语音模型或共享记忆访问。

修复分支在 v3.1 启动说明中新增 §0A：将明确指令与上下文关联、实际调用工具而非确认意图、五项独立语音测试，以及禁止过早声明 PASS。更新文件已回读，原有章节保留。V1–V5 需要语音界面中的操作者，尚未执行。第二阶段仍未开放。回滚：撤销修复分支的提交。准备期间未修改主分支。

## EN
Command continuity and execution acknowledgements failed in a voice conversation. The platform root cause is unconfirmed. GitHub reads were verified; four reachable remote nodes returned expected results, with one shell reporting a deleted working directory. Switching to an existing absolute directory enabled command execution. A persistent startup fix for that node is not verified. These probes do not test the voice model or shared memory access.

The fix branch adds §0A to startup prompt v3.1: explicit command context resolution, actual tool calls rather than acknowledgements of intent, five separate voice tests, and no premature PASS. Updated file content was read back and prior sections preserved. Live V1–V5 require an operator in the voice interface and remain untested. Stage two remains closed. Rollback: revert the fix-branch commits. Main was not changed during preparation.

Source: [startup prompt](../../%D0%94%D0%BE%D0%B1%D1%80%D0%BE%D0%B5%20%D1%83%D1%82%D1%80%D0%BE/README.md).
