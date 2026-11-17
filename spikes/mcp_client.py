"""Минимальный клиент T-Invest MCP для разведочных скриптов (песочница).

Только стандартная библиотека. Токен берётся из .env (TOKEN=...), в вывод не попадает.
"""

from __future__ import annotations

import json
import ssl
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = "https://sandbox-invest-public-api.tbank.ru/mcp"
OUT = ROOT / "out"


def read_token() -> str:
    for line in (ROOT.parent / ".env").read_text(encoding="utf-8").splitlines():
        if line.startswith("TOKEN="):
            return line.split("=", 1)[1].strip().strip("\"'")
    raise SystemExit("в .env нет строки TOKEN=")


CTX = ssl.create_default_context(cafile=str(ROOT / "certs" / "russian_trusted_ca.pem"))
TOKEN = read_token()
session_id: str | None = None
_next_id = 0


def rpc(method: str, params: dict | None = None, *, notify: bool = False) -> tuple[dict, dict | None]:
    """Шлёт JSON-RPC, возвращает (заголовки ответа, тело). Тело приходит JSON или SSE."""
    global session_id, _next_id
    body: dict = {"jsonrpc": "2.0", "method": method}
    if not notify:
        _next_id += 1
        body["id"] = _next_id
    if params is not None:
        body["params"] = params
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    if session_id:
        headers["Mcp-Session-Id"] = session_id
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=headers, method="POST")
    try:
        resp = urllib.request.urlopen(req, context=CTX, timeout=60)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{method}: HTTP {e.code} {e.read().decode(errors='replace')[:500]}")
    with resp:
        hdrs = {k.lower(): v for k, v in resp.headers.items()}
        raw = resp.read().decode()
    session_id = hdrs.get("mcp-session-id", session_id)
    if not raw.strip():
        return hdrs, None
    if "text/event-stream" in hdrs.get("content-type", ""):
        data = [line[5:].strip() for line in raw.splitlines() if line.startswith("data:")]
        return hdrs, json.loads(data[-1])
    return hdrs, json.loads(raw)


def init() -> tuple[dict, dict]:
    hdrs, body = rpc(
        "initialize",
        {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "agent-gateway-spike", "version": "0"},
        },
    )
    rpc("notifications/initialized", notify=True)
    return hdrs, body or {}


def call_tool(name: str, arguments: dict | None = None) -> dict:
    """Возвращает result вызова инструмента (или объект error) как есть."""
    _, body = rpc("tools/call", {"name": name, "arguments": arguments or {}})
    body = body or {}
    return body.get("result", {"jsonrpc_error": body.get("error")})


def save(name: str, data: object) -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
