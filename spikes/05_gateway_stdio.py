"""Разведка 5: шлюз как stdio-сервер для настоящего MCP-клиента (Claude Code, Claude Desktop).

Тот же прокси, что в разведке 4, плюс подмена схемы: у invest_create_order появляется
обязательное поле reason (обоснование агента). Торговые вызовы в банк не уходят.

Сервер:  PYTHONPATH=spikes uv run --with fastmcp python spikes/05_gateway_stdio.py
Самопроверка через stdio-клиент:  ... spikes/05_gateway_stdio.py --selftest
"""

from __future__ import annotations

import asyncio
import importlib
import sys

from fastmcp.server.middleware import Middleware

spike4 = importlib.import_module("04_fastmcp_proxy")


class ReasonField(Middleware):
    async def on_list_tools(self, context, call_next):
        tools = await call_next(context)
        out = []
        for tool in tools:
            if tool.name == "invest_create_order":
                schema = dict(tool.parameters)
                schema["properties"] = {
                    **schema["properties"],
                    "reason": {"type": "string", "description": "Зачем эта заявка, одной фразой."},
                }
                schema["required"] = [*schema.get("required", []), "reason"]
                tool = tool.model_copy(update={"parameters": schema})
            out.append(tool)
        return out


def build():
    gateway = spike4.build_gateway()
    gateway.add_middleware(ReasonField())
    return gateway


async def selftest() -> None:
    from fastmcp import Client
    from fastmcp.client.transports import StdioTransport

    transport = StdioTransport(sys.executable, [__file__], env={"PYTHONPATH": str(spike4.ROOT)})
    async with Client(transport) as agent:
        tools = {t.name: t for t in await agent.list_tools()}
        order = tools["invest_create_order"].input_schema
        print("инструментов по stdio:", len(tools))
        print("reason в схеме заявки:", "reason" in order["properties"], "| обязательные:", order["required"])
        result = await agent.call_tool("invest_create_order", {
            "accountId": "any", "instrumentId": "SBER_TQBR", "quantity": 1,
            "direction": "ORDER_DIRECTION_BUY", "orderType": "ORDER_TYPE_MARKET",
            "confirmMarginTrade": False, "reason": "проверка"})
        print("ответ на заявку:", result.content[0].text)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        asyncio.run(selftest())
    else:
        build().run(transport="stdio", show_banner=False)
