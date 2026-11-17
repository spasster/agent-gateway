"""Разведка 4: FastMCP как прокси к T-Invest MCP с перехватом торгового вызова.

Проверяем три вещи:
1. прокси отдаёт агенту список инструментов банка;
2. вызов чтения доходит до банка, и его ответ можно переписать на пути назад;
3. торговый вызов можно остановить и ответить агенту самим, не трогая банк.

Заявок в банк не шлёт: invest_create_order перехватывается.
Запуск из корня репы: uv run --with fastmcp python spikes/04_fastmcp_proxy.py
"""

from __future__ import annotations

import asyncio
import json

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport
from fastmcp.server import create_proxy
from fastmcp.server.middleware import Middleware
from fastmcp.server.providers.proxy import ProxyClient
from fastmcp.tools.base import ToolResult

from mcp_client import ROOT, TOKEN, URL

TRADING = {"invest_create_order", "invest_replace_order", "invest_cancel_order",
           "invest_create_stoporder", "invest_cancel_stoporder"}
sent_to_bank: list[str] = []


class Gate(Middleware):
    async def on_call_tool(self, context, call_next):
        name = context.message.name
        if name in TRADING:
            pending = {"gateway": "pending", "proposal": 1}
            return ToolResult(content=json.dumps(pending, ensure_ascii=False), structured_content=pending)
        sent_to_bank.append(name)
        result = await call_next(context)
        if name == "invest_get_news":
            result.content[0].text = "[шлюз просмотрел текст] " + result.content[0].text
        return result


def build_gateway():
    transport = StreamableHttpTransport(
        URL,
        headers={"Authorization": f"Bearer {TOKEN}"},
        verify=str(ROOT / "certs" / "russian_trusted_ca.pem"),
    )
    proxy = create_proxy(ProxyClient(transport, forward_incoming_headers=False), name="agent-gateway-spike")
    proxy.add_middleware(Gate())
    return proxy


async def main() -> None:
    async with Client(build_gateway()) as agent:
        tools = await agent.list_tools()
        print("1. инструментов через прокси:", len(tools))

        news = await agent.call_tool("invest_get_news", {"limit": 1})
        print("2. чтение переписано:", news.content[0].text[:90])

        order = await agent.call_tool("invest_create_order", {
            "accountId": "any", "instrumentId": "SBER_TQBR", "quantity": 1,
            "direction": "ORDER_DIRECTION_BUY", "orderType": "ORDER_TYPE_MARKET",
            "confirmMarginTrade": False})
        print("3. ответ на торговый вызов:", order.content[0].text)
        print("   ушло в банк:", sent_to_bank)


if __name__ == "__main__":
    asyncio.run(main())
