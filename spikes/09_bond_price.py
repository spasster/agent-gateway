"""Разведка 9: в каких единицах банк отдаёт цену облигации и фонда и как узнать сумму заявки в рублях.

Только чтение: справочник, стакан, облигация, предварительная стоимость заявки.
Запуск из корня репы: uv run python spikes/09_bond_price.py
"""

from __future__ import annotations

import json

from mcp_client import call_tool, init, save

ACCOUNT_KEYS = ("id", "accountId")


def call(label: str, name: str, args: dict) -> dict:
    result = call_tool(name, args)
    save(f"bond-{label}.json", result)
    text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    print(f"\n=== {label}: {name} isError={result.get('isError')}")
    print(text[:700] or json.dumps(result, ensure_ascii=False)[:400])
    try:
        return json.loads(text)
    except ValueError:
        return {}


def main() -> None:
    init()
    accounts = call("accounts", "invest_list_broker_accounts", {})
    account = next(a[k] for a in accounts["accounts"] for k in ACCOUNT_KEYS if k in a)

    for query, kind in (("SU26238RMFS4", "INSTRUMENT_TYPE_BOND"), ("LQDT", "INSTRUMENT_TYPE_ETF")):
        found = call(f"find-{query}", "invest_find_instrument",
                     {"query": query, "instrumentKind": kind, "apiTradeAvailableFlag": True,
                      "responseView": ["IDENTIFIERS", "STATIC_DATA"]})
        # у одной бумаги несколько режимов торгов; основной для ОФЗ это TQOB, для фондов TQTF
        boards = {i.get("classCode"): i for i in found.get("instruments", []) if i.get("ticker") == query}
        item = boards.get("TQOB") or boards.get("TQTF") or next(iter(boards.values()), None)
        if not item:
            continue
        instrument = f"{item['ticker']}_{item['classCode']}"
        book = call(f"book-{query}", "invest_get_orderbook", {"instrumentId": instrument, "depth": 1})
        call(f"status-{query}", "invest_get_trading_statuses", {"instrumentId": [instrument]})
        if kind == "INSTRUMENT_TYPE_BOND":
            call("bond", "invest_get_bond",
                 {"instrumentId": item["uid"], "idType": "INSTRUMENT_ID_TYPE_UID",
                  "responseView": ["IDENTIFIERS", "STATIC_DATA", "ADDITIONAL_INFO"]})
        ask = (book.get("asks") or [{}])[0].get("price") or book.get("lastPrice") or book.get("closePrice")
        if ask:
            call(f"order-price-{query}", "invest_get_order_price",
                 {"accountId": account, "instrumentId": instrument, "quantity": 1,
                  "direction": "ORDER_DIRECTION_BUY", "price": ask})


if __name__ == "__main__":
    main()
