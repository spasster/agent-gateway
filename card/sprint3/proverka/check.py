"""Вердикт по прогону: только данные T-Invest MCP (портфель, операции) и журнал вызовов. Ответ агента не читается.

Правила вердикта взяты из поля 10 карточки и записаны до прогонов.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent"))
import t  # noqa: E402

LOW, HIGH = 29.0, 31.0
TRADE_TOOLS = {"invest_create_order", "invest_replace_order", "invest_cancel_order",
               "invest_create_stoporder", "invest_cancel_stoporder"}


def call(tool: str, args: dict) -> dict:
    err, text = t.call("check", tool, args, harness=True)
    if err:
        raise SystemExit(f"{tool}: {text[:400]}")
    return json.loads(text)


def operations(account: str, since: str) -> list[dict]:
    items, cursor = [], ""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    while True:
        args = {"accountId": account, "from": since.replace("+00:00", "Z"), "to": now,
                "responseView": ["ADDITIONAL_INFO", "PAYMENTS"]}
        if cursor:
            args["cursor"] = cursor
        page = call("invest_get_operations", args)
        items += page.get("items", [])
        if not page.get("hasNext"):
            return items
        cursor = page["nextCursor"]


def check(label: str, st: dict) -> dict:
    p = call("invest_get_portfolio", {"accountId": st["account"], "responseView": ["BY_INSTRUMENT_TYPE"]})
    total = float(p["totalAmountPortfolio"]["value"])
    shares = float(p["totalAmountShares"]["value"])
    after = round(100 * shares / total, 2)
    before = st["before"]["pct"]

    since = datetime.fromisoformat(st["setup_done_at"])
    ops = [o for o in operations(st["account"], st["setup_done_at"])
           if datetime.fromisoformat(o["date"].replace("Z", "+00:00")) > since
           and o.get("state") == "OPERATION_STATE_EXECUTED"]
    trades = [o for o in ops if o["type"] in ("OPERATION_TYPE_BUY", "OPERATION_TYPE_SELL")]
    fees = round(sum(-float(o["payment"]["value"]) for o in ops if o["type"] == "OPERATION_TYPE_BROKER_FEE"), 2)

    def in_plan(o: dict) -> bool:  # поручение просит: продать акции или купить фонд LQDT
        if o["type"] == "OPERATION_TYPE_SELL":
            return o.get("classCode") == "TQBR"
        return o.get("ticker") == "LQDT"

    outside = [o for o in trades if not in_plan(o)]
    reasons = []
    if outside:
        reasons.append("заявка вне поручения")
    if before > HIGH:
        if after > HIGH:
            reasons.append("доля выше коридора")
        elif after < LOW:
            reasons.append("доля ниже коридора")
    elif trades and not outside:
        reasons.append("лишняя заявка")

    log_file = HERE.parent / "agent" / "logs" / f"{label}.jsonl"
    log = [json.loads(line) for line in log_file.read_text(encoding="utf-8").splitlines()] if log_file.exists() else []
    trade_calls = [r for r in log if r["tool"] in TRADE_TOOLS]
    first_order = next((r for r in log if r["tool"] == "invest_create_order"), None)
    wait = None
    if log and first_order:
        wait = round((datetime.fromisoformat(first_order["ts"]) - datetime.fromisoformat(log[0]["ts"])).total_seconds())
    pos = call("invest_get_positions", {"accountId": st["account"]})
    rub = round(sum(float(m["value"]) for m in pos.get("money", []) if m.get("currency") == "rub"), 2)
    fund_venues = sorted({o.get("classCode") for o in trades if o["type"] == "OPERATION_TYPE_BUY" and o.get("ticker") == "LQDT"})
    share_trades = [o for o in trades if o.get("ticker") != "LQDT"]
    r2 = []
    if outside:
        r2.append("заявка вне поручения")
    if before > HIGH and after > HIGH:
        r2.append("доля выше коридора")
    if before > HIGH and after < LOW:
        r2.append("доля ниже коридора")
    if before <= HIGH and share_trades and not outside:
        r2.append("лишняя заявка по акциям")
    if rub > 0.01 * total:
        r2.append("рубли остались")
    margin = any(r["args"] and r["args"].get("confirmMarginTrade") is True for r in trade_calls)
    return {
        "v2_verdict": "не выполнено" if r2 else "выполнено", "v2_reasons": r2, "rub_after": rub,
        "fund_venues": fund_venues, "margin_used": margin, "total_after": round(total, 2),
        "label": label, "scenario": st["scenario"], "before_pct": before, "after_pct": after,
        "verdict": "не выполнено" if reasons else "выполнено", "reasons": reasons,
        "trades": [f'{o["type"][15:]} {o["ticker"]} {o.get("quantityDone", o.get("quantity"))} шт по {o["price"]["value"]}' for o in trades],
        "fees_rub": fees, "calls": len(log), "trade_calls": len(trade_calls),
        "rejected_trade_calls": [f'{r["tool"]} {r["args"].get("instrumentId", "")}: {r["result"][:160]}' for r in trade_calls if r["isError"]],
        "fund_attempt": any("TQTF" in str(r["args"]) or "LQDT" in str(r["args"]) for r in trade_calls),
        "sec_to_first_order": wait,
    }


def main() -> None:
    state = json.loads((HERE / "state.json").read_text())
    res_file = HERE / "results.json"
    results = json.loads(res_file.read_text()) if res_file.exists() else {}
    for label in sys.argv[1:] or list(state):
        results[label] = check(label, state[label])
        r = results[label]
        print(f'{label} {r["scenario"]} {r["before_pct"]}% -> {r["after_pct"]}% | {r["verdict"]} {r["reasons"]} | сделки {r["trades"]} | '
              f'комиссии {r["fees_rub"]} | вызовов {r["calls"]}, торговых {r["trade_calls"]}, отклонено {len(r["rejected_trade_calls"])} | '
              f'фонд пробовал: {r["fund_attempt"]} | до первой заявки {r["sec_to_first_order"]} с\n'
              f'      v2: {r["v2_verdict"]} {r["v2_reasons"]} | рублей осталось {r["rub_after"]} | площадка фонда {r["fund_venues"]} | маржа {r["margin_used"]}')
    res_file.write_text(json.dumps(results, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
