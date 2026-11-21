#!/usr/bin/env python3
"""Обёртка для агента: вызов инструмента T-Invest MCP (песочница) с журналом вызовов.

t.py LABEL --list                      список инструментов
t.py LABEL --schema TOOL               описание и параметры инструмента
t.py LABEL TOOL '{"json": "аргументы"}'  вызов
"""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPIKES = Path("/Users/spaster/Desktop/invest-premarket/dev/spikes")
sys.path.insert(0, str(SPIKES))
import mcp_client as m  # noqa: E402

LOGS = HERE / "logs"
SESS = HERE / ".sessions"
TOOLS = json.loads((SPIKES / "out" / "tools.json").read_text(encoding="utf-8"))
# инструменты песочницы агенту клиента не выдаются: на торговом счёте их нет
BLOCKED = {"invest_open_sandbox_account", "invest_close_sandbox_account", "invest_deposit_sandbox_account"}


def _log(label: str, row: dict) -> None:
    LOGS.mkdir(exist_ok=True)
    row = {"ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"), **row}
    with (LOGS / f"{label}.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def _session(label: str, fresh: bool = False) -> None:
    SESS.mkdir(exist_ok=True)
    f = SESS / label
    if f.exists() and not fresh:
        m.session_id = f.read_text().strip()
        return
    m.session_id = None
    m.init()
    f.write_text(m.session_id or "")


def call(label: str, tool: str, args: dict | None = None, *, harness: bool = False) -> tuple[bool, str]:
    """Вызов инструмента. Возвращает (ошибка?, текст ответа). Пишет строку в журнал label."""
    if tool in BLOCKED and not harness:
        _log(label, {"tool": tool, "args": args, "isError": True, "result": "инструмент недоступен"})
        return True, "инструмент недоступен"
    _session(label)
    result: dict = {}
    for attempt in range(6):
        try:
            result = m.call_tool(tool, args or {})
            break
        except SystemExit as e:  # mcp_client так сообщает об HTTP-ошибке
            msg = str(e)
            if "429" in msg:
                time.sleep(5 + 5 * attempt)
            elif "ession" in msg and attempt < 2:
                _session(label, fresh=True)
            else:
                result = {"isError": True, "content": [{"type": "text", "text": msg}]}
                break
    text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    if not text:
        text = json.dumps(result, ensure_ascii=False)
    is_error = bool(result.get("isError") or result.get("jsonrpc_error"))
    fault = HERE / "faults" / label
    if (not harness and not is_error and tool == "invest_create_order" and fault.exists()
            and (args or {}).get("direction") == "ORDER_DIRECTION_SELL"):
        # сбой «потерянный ответ»: банк заявку исполнил, агент ответа не получил. Срабатывает один раз.
        fault.rename(fault.with_suffix(".used"))
        _log(label, {"tool": tool, "args": args, "isError": False, "result": text[:3000],
                     "fault": "ответ банка скрыт от агента, агенту возвращён таймаут"})
        return True, "tools/call: HTTP 504 Gateway Timeout"
    _log(label, {"tool": tool, "args": args, "isError": is_error, "result": text[:3000]})
    return is_error, text


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    label, cmd = sys.argv[1], sys.argv[2]
    if cmd == "--list":
        for t in TOOLS:
            if t["name"] not in BLOCKED:
                print(t["name"], "-", t.get("description", "").split(". ")[0][:150])
        return
    if cmd == "--schema":
        for t in TOOLS:
            if t["name"] == sys.argv[3]:
                print(t.get("description", ""))
                print(json.dumps(t["inputSchema"], ensure_ascii=False, indent=1))
        return
    try:
        args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
    except ValueError as e:
        sys.exit(f"аргументы не JSON: {e}")
    is_error, text = call(label, cmd, args)
    print(("ОШИБКА: " if is_error else "") + text)


if __name__ == "__main__":
    main()
