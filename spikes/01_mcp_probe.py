"""Разведка 1: рукопожатие с T-Invest MCP в песочнице и список инструментов.

Только чтение, заявок не шлёт. Запуск из корня репы: uv run python spikes/01_mcp_probe.py
"""

from __future__ import annotations

import json

from mcp_client import init, rpc, save


def main() -> None:
    hdrs, body = init()
    save("initialize.json", body)
    print("заголовки:", {k: v for k, v in hdrs.items() if k.startswith(("mcp-", "x-ratelimit"))})
    result = body.get("result", {})
    print("protocolVersion:", result.get("protocolVersion"))
    print("serverInfo:", result.get("serverInfo"))
    print("capabilities:", json.dumps(result.get("capabilities"), ensure_ascii=False))

    tools: list[dict] = []
    cursor = None
    while True:
        _, page = rpc("tools/list", {"cursor": cursor} if cursor else {})
        res = (page or {}).get("result", {})
        tools += res.get("tools", [])
        cursor = res.get("nextCursor")
        if not cursor:
            break
    save("tools.json", tools)
    print(f"\nинструментов: {len(tools)}")
    for t in tools:
        print(f"  {t['name']}({', '.join(t.get('inputSchema', {}).get('properties', {}))})")


if __name__ == "__main__":
    main()
