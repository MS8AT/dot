"""Локальный клиент учебного поля. Без команды работает как MCP-сервер stdio."""

import json
import re
import sys
from http.client import HTTPConnection, HTTPException
from pathlib import Path

ROLES = {"moroz": "Дед Мороз", "sneg": "Снегурочка"}
KEY_ERROR = "Ключ недоступен или устарел. Запустите панель и перезапустите агента."
VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
PERCENT = {"type": "integer", "minimum": 0, "maximum": 100}
ACTIONS = {
    "status": ("Узнать состояние учебного поля и чей сейчас ход.", {}),
    "move": ("Переместить палочку. x от левого края, y от верхнего, в процентах.",
             {"x": PERCENT, "y": PERCENT}),
    "press": ("Нажать один раз в текущей точке учебного поля.", {}),
    "scroll": ("Прокрутить учебное поле на шаг вверх (up) или вниз (down).",
               {"direction": {"type": "string", "enum": ["up", "down"]}}),
    "pass": ("Передать ход второму участнику.", {}),
    "release": ("Вернуть ход человеку.", {}),
}


def failure(message):
    return {"ok": False, "error": message}


def encode(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def unique_names(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Повтор поля")
    return obj


def load_key(role):
    if role not in ROLES:
        return None
    path = Path(__file__).resolve().parent / "local" / (role + ".key")
    try:
        key = path.read_text(encoding="ascii").strip()
    except (OSError, UnicodeError):
        return None
    return key if re.fullmatch(r"[0-9a-fA-F]{64}", key) else None


def call(key, action, args, expected=None):
    if not isinstance(action, str) or action not in ACTIONS:
        return failure("Неизвестная команда учебного поля.")
    if not isinstance(args, dict) or args.keys() != ACTIONS[action][1].keys():
        return failure("Проверьте обязательные поля команды. Лишние поля запрещены.")
    if action == "move" and not all(type(v) is int and 0 <= v <= 100 for v in args.values()):
        return failure("Координаты x и y должны быть целыми от 0 до 100.")
    if action == "scroll" and args["direction"] not in ("up", "down"):
        return failure("Направление прокрутки должно быть up или down.")
    if not key:
        return failure(KEY_ERROR)

    payload = {"action": action, **args}
    if action != "status":
        # Сверяем номер хода перед каждым шагом. Повторять шаг после отказа нельзя.
        status = _post(key, {"action": "status"})
        if not status["ok"]:
            return status
        state = status.get("state")
        if not isinstance(state, dict) or type(state.get("turn")) is not int:
            return failure("Панель не сообщила номер хода. Команда не отправлена.")
        if expected is not None and state["turn"] != expected:
            return failure("Старый ход. Вызовите winter_status и заново решите, что сделать.")
        payload["turn"] = state["turn"]
    return _post(key, payload)


def _post(key, payload):
    conn = HTTPConnection("127.0.0.1", 18777, timeout=3)
    try:
        conn.request("POST", "/api/agent", encode(payload),
                     {"Content-Type": "application/json", "Authorization": "Bearer " + key})
        response = conn.getresponse()
        if response.status in (401, 403):
            return failure(KEY_ERROR)
        if response.status in (200, 400, 409):
            body = response.read(1_048_577)
            if len(body) > 1_048_576:
                raise ValueError("Слишком большой ответ панели")
            data = json.loads(body.decode("utf-8"), object_pairs_hook=unique_names)
            if (isinstance(data, dict) and type(data.get("ok")) is bool
                    and (response.status == 200 or not data["ok"])
                    and key.lower() not in encode(data).lower()):
                return {k: data[k] for k in ("ok", "state", "error") if k in data}
    except (OSError, HTTPException, ValueError, RecursionError):
        pass
    finally:
        conn.close()
    return failure("Нет подтверждения от панели. Проверьте состояние перед повтором команды.")


def tool_list():
    tools = []
    for action, (description, fields) in ACTIONS.items():
        if action != "status":
            fields = dict(fields, turn={"type": "integer", "minimum": 1,
                                        "description": "state.turn из winter_status при принятии решения"})
        tools.append({"name": "winter_" + action, "description": description,
                      "inputSchema": {"type": "object", "properties": fields,
                                      "required": list(fields), "additionalProperties": False}})
    return tools


def rpc(request, role, key):
    def error(code, message):
        return {"jsonrpc": "2.0", "id": ident, "error": {"code": code, "message": message}}

    ident = None
    if (not isinstance(request, dict) or request.get("jsonrpc") != "2.0"
            or not isinstance(request.get("method"), str)):
        return error(-32600, "Некорректный запрос JSON-RPC.")
    if "id" not in request:  # Уведомления, включая notifications/initialized, не выполняют шаги.
        return None
    if type(request["id"]) not in (int, str):
        return error(-32600, "Некорректный идентификатор запроса.")
    ident = request["id"]
    method = request["method"]
    params = request.get("params", {})
    if not isinstance(params, dict):
        return error(-32602, "Ожидается объект параметров.")
    if method == "initialize":
        version = params.get("protocolVersion")
        result = {
            "protocolVersion": version if version in VERSIONS else VERSIONS[0],
            "serverInfo": {"name": "winter-" + role, "version": "1.0.0"},
            "capabilities": {"tools": {}},
            "instructions": f"Ваша роль — {ROLES[role]}. Действуйте только в учебном поле, "
                            "когда человек разрешил игру и ход у вас. Один вызов даёт один шаг.",
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": tool_list()}
    elif method == "tools/call":
        name = params.get("name")
        if not isinstance(name, str) or not name.startswith("winter_") or name[7:] not in ACTIONS:
            return error(-32602, "Неизвестный инструмент.")
        args = params.get("arguments", {})
        if name == "winter_status":
            data = call(key, "status", args)
        elif not isinstance(args, dict) or type(args.get("turn")) is not int or args["turn"] < 1:
            data = failure("Сначала вызовите winter_status и передайте его state.turn.")
        else:
            data = call(key, name[7:], {k:v for k,v in args.items() if k != "turn"}, args["turn"])
        result = {"content": [{"type": "text", "text": encode(data)}], "isError": not data["ok"]}
    else:
        return error(-32601, "Неизвестный метод.")
    return {"jsonrpc": "2.0", "id": ident, "result": result}


def emit(data):
    sys.stdout.buffer.write((encode(data) + "\n").encode("utf-8", "backslashreplace"))
    sys.stdout.buffer.flush()


def main(argv):
    if not argv or argv[0] not in ROLES:
        emit(failure("Укажите профиль moroz или sneg."))
        return 2
    role = argv[0]
    key = load_key(role)
    if len(argv) > 1:
        action, *values = argv[1:]
        if action not in ACTIONS or len(values) != len(ACTIONS[action][1]):
            emit(failure("Команды: status, move X Y, press, scroll up|down, pass, release."))
            return 2
        if action == "move" and all(re.fullmatch(r"[0-9]{1,3}", v) for v in values):
            values = list(map(int, values))
        data = call(key, action, dict(zip(ACTIONS[action][1], values, strict=True)))
        emit(data)
        return 0 if data["ok"] else 1

    for line in sys.stdin.buffer:
        try:
            request = json.loads(line.decode("utf-8"), object_pairs_hook=unique_names)
            reply = rpc(request, role, key)
        except (ValueError, RecursionError):
            reply = {"jsonrpc": "2.0", "id": None,
                     "error": {"code": -32700, "message": "Ошибка чтения JSON."}}
        if reply is not None:
            emit(reply)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
