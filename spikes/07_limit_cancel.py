"""Разведка 7: лимитная заявка, отмена, стоп, лот и формат ошибок в песочнице.

Что смотрим: размер лота из справочника; статус торгов и стакан в момент запуска;
лимитная покупка далеко от рынка и её вид в списке активных; две продажи одних и тех же
бумаг подряд; стоп на позицию и продажа поверх него; отмена, повторная отмена и отмена
чужого номера; заявка с кривыми полями. В конце всё выставленное снимается.
Запуск из корня репы: uv run python spikes/07_limit_cancel.py
"""

from __future__ import annotations

import json

from mcp_client import call_tool, init, save

INSTRUMENT = "SBER_TQBR"


def call(label: str, name: str, args: dict | None = None) -> dict:
    result = call_tool(name, args)
    save(f"limit-{label}.json", result)
    text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    print(f"\n=== {label}: {name} isError={result.get('isError')}")
    print(text[:900] or json.dumps(result, ensure_ascii=False)[:600])
    try:
        return json.loads(text)
    except ValueError:
        return {}


def num(money: dict | None) -> float:
    return float((money or {}).get("value", 0) or 0)


def main() -> None:
    init()
    accounts = call("accounts", "invest_list_broker_accounts", {})
    account = (accounts.get("accounts") or [{}])[0].get("id")
    print("\nсчёт:", account)

    call("instrument", "invest_find_instrument",
         {"query": "SBER", "instrumentKind": "INSTRUMENT_TYPE_SHARE", "apiTradeAvailableFlag": True,
          "responseView": ["IDENTIFIERS", "STATIC_DATA"]})
    call("status", "invest_get_trading_statuses", {"instrumentId": [INSTRUMENT]})
    book = call("orderbook", "invest_get_orderbook", {"instrumentId": INSTRUMENT, "depth": 1})
    call("last-trades", "invest_get_last_trades", {"instrumentId": INSTRUMENT})
    call("max-lots", "invest_get_max_lots", {"accountId": account, "instrumentId": INSTRUMENT})
    positions = call("positions", "invest_get_positions", {"accountId": account})

    last = num(book.get("lastPrice")) or num(book.get("closePrice")) or 300.0
    low = {"value": f"{round(last * 0.93, 0):.0f}"}
    high = {"value": f"{round(last * 1.07, 0):.0f}"}
    base = {"accountId": account, "instrumentId": INSTRUMENT, "orderType": "ORDER_TYPE_LIMIT",
            "priceType": "PRICE_TYPE_CURRENCY", "confirmMarginTrade": False}

    buy = call("buy-limit", "invest_create_order",
               dict(base, quantity=1, direction="ORDER_DIRECTION_BUY", price=low))
    sell_1 = call("sell-all", "invest_create_order",
                  dict(base, quantity=2, direction="ORDER_DIRECTION_SELL", price=high))
    sell_2 = call("sell-all-again", "invest_create_order",
                  dict(base, quantity=2, direction="ORDER_DIRECTION_SELL", price=high))
    call("orders-active", "invest_get_orders", {"accountId": account, "responseView": ["FULL"]})
    call("positions-blocked", "invest_get_positions", {"accountId": account})

    for label, order in (("buy", buy), ("sell-1", sell_1), ("sell-2", sell_2)):
        if order.get("orderId"):
            call(f"cancel-{label}", "invest_cancel_order", {"accountId": account, "orderId": order["orderId"]})
    if buy.get("orderId"):
        call("cancel-twice", "invest_cancel_order", {"accountId": account, "orderId": buy["orderId"]})
    call("cancel-unknown", "invest_cancel_order", {"accountId": account, "orderId": "00000000000"})

    stop = call("stop-loss", "invest_create_stoporder",
                {"accountId": account, "instrumentId": INSTRUMENT, "quantity": 2,
                 "direction": "STOP_ORDER_DIRECTION_SELL", "stopOrderType": "STOP_ORDER_TYPE_STOP_LOSS",
                 "stopPrice": low, "expirationType": "STOP_ORDER_EXPIRATION_TYPE_GOOD_TILL_CANCEL",
                 "exchangeOrderType": "EXCHANGE_ORDER_TYPE_MARKET", "confirmMarginTrade": False})
    call("stoporders", "invest_get_stoporders", {"accountId": account})
    over = call("sell-over-stop", "invest_create_order",
                dict(base, quantity=2, direction="ORDER_DIRECTION_SELL", price=high))
    if over.get("orderId"):
        call("cancel-over", "invest_cancel_order", {"accountId": account, "orderId": over["orderId"]})
    stop_id = stop.get("stopOrderId")
    if stop_id:
        call("cancel-stop", "invest_cancel_stoporder", {"accountId": account, "stopOrderId": stop_id})

    call("bad-zero", "invest_create_order", dict(base, quantity=0, direction="ORDER_DIRECTION_BUY", price=low))
    call("bad-instrument", "invest_create_order",
         dict(base, instrumentId="NOPE_TQBR", quantity=1, direction="ORDER_DIRECTION_BUY", price=low))
    call("bad-far-price", "invest_create_order",
         dict(base, quantity=1, direction="ORDER_DIRECTION_BUY", price={"value": "1"}))
    call("orders-end", "invest_get_orders", {"accountId": account})
    call("stoporders-end", "invest_get_stoporders", {"accountId": account})


if __name__ == "__main__":
    main()
