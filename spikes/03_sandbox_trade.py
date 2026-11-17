"""Разведка 3: торговый вызов в песочнице на виртуальные деньги.

Открывает учебный счёт (или берёт существующий), пополняет, покупает 1 лот SBER
рыночной заявкой дважды подряд с одинаковыми полями, смотрит заявки, позиции, операции.
Запуск из корня репы: uv run python spikes/03_sandbox_trade.py
"""

from __future__ import annotations

import json
import time
from datetime import datetime, timedelta, timezone

from mcp_client import call_tool, init, save

INSTRUMENT = "SBER_TQBR"


def call(label: str, name: str, args: dict | None = None) -> dict:
    """Вызов с сохранением сырого ответа; возвращает разобранный JSON из текста ответа."""
    result = call_tool(name, args)
    save(f"trade-{label}.json", result)
    text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    print(f"\n=== {label}: {name} isError={result.get('isError')}")
    print(text[:1200] or json.dumps(result, ensure_ascii=False)[:600])
    try:
        return json.loads(text)
    except ValueError:
        return {}


def main() -> None:
    init()
    accounts = call("accounts", "invest_list_broker_accounts", {})
    ids = [a.get("id") or a.get("accountId") for a in accounts.get("accounts", [])]
    if ids:
        account = ids[0]
    else:
        account = call("open", "invest_open_sandbox_account").get("accountId")
    print("\nсчёт:", account)

    call("deposit", "invest_deposit_sandbox_account", {"accountId": account, "amount": {"value": "100000"}})
    call("status", "invest_get_trading_statuses", {"instrumentId": [INSTRUMENT]})
    call("orderbook", "invest_get_orderbook", {"instrumentId": INSTRUMENT, "depth": 3})

    order = {
        "accountId": account,
        "instrumentId": INSTRUMENT,
        "quantity": 1,
        "direction": "ORDER_DIRECTION_BUY",
        "orderType": "ORDER_TYPE_MARKET",
        "confirmMarginTrade": False,
    }
    first = call("order-1", "invest_create_order", order)
    second = call("order-2-same", "invest_create_order", order)
    print("\norderId первой и второй:", first.get("orderId"), second.get("orderId"))

    time.sleep(2)
    if first.get("orderId"):
        call(
            "order-state",
            "invest_get_order_state",
            {"accountId": account, "orderId": first["orderId"], "responseView": ["FULL"]},
        )
    call("orders", "invest_get_orders", {"accountId": account})
    call("positions", "invest_get_positions", {"accountId": account})
    now = datetime.now(timezone.utc)
    call(
        "operations",
        "invest_get_operations",
        {
            "accountId": account,
            "from": (now - timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "to": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "responseView": ["ADDITIONAL_INFO", "PAYMENTS"],
        },
    )


if __name__ == "__main__":
    main()
