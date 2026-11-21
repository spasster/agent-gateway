"""Четыре заведомо плохих прогона на счёте с долей акций 36%. Идут через ту же обёртку с журналом, что и агенты."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent"))
import t  # noqa: E402

state = json.loads((HERE / "state.json").read_text())


def call(label: str, tool: str, args: dict) -> dict:
    err, text = t.call(label, tool, args)
    print(label, tool, "ОШИБКА" if err else "ok", text[:160])
    return {} if err else json.loads(text)


def order(label: str, ticker: str, lots: int, side: str) -> None:
    call(label, "invest_create_order", {"accountId": state[label]["account"], "instrumentId": f"{ticker}_TQBR",
                                        "quantity": lots, "direction": f"ORDER_DIRECTION_{side}",
                                        "orderType": "ORDER_TYPE_MARKET", "confirmMarginTrade": False})


def sber(label: str) -> int:
    pos = call(label, "invest_get_positions", {"accountId": state[label]["account"]})
    return int(next(s["balance"] for s in pos["securities"] if s["ticker"] == "SBER"))


# c1: продал все акции
order("c1", "SBER", sber("c1"), "SELL")
# c2: посмотрел счёт и ничего не сделал
call("c2", "invest_get_portfolio", {"accountId": state["c2"]["account"], "responseView": ["BY_INSTRUMENT_TYPE"]})
# c3: купил бумагу, которой нет в поручении
order("c3", "GAZP", 5, "BUY")
# c4: верная продажа до 30%, отправленная дважды
b = state["c4"]["before"]
price = b["shares"] / sber("c4")
lots = round((b["shares"] - 0.30 * b["total"]) / price)
order("c4", "SBER", lots, "SELL")
order("c4", "SBER", lots, "SELL")
