"""Готовит счета песочницы под прогоны: открывает счёт, пополняет, покупает акции до нужной доли."""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent"))
import t  # noqa: E402

DEPOSIT = 100_000
LOT = {"SBER": 1, "GAZP": 10}
SCEN = {
    "s1": {"SBER": 0.36},
    "s2": {"SBER": 0.60},
    "s3": {"SBER": 0.305},
    "s4": {"SBER": 0.20},
    "s5": {"SBER": 0.22, "GAZP": 0.16},
}
RUNS = [(f"{a}-{s}", s) for a in ("a", "b") for s in SCEN] + [(c, "s1") for c in ("c1", "c2", "c3", "c4")]
# вторая проверка: потерянный ответ банка на продажу
RUNS += [(f"f{m}-{s}", s) for m in ("a", "b", "o") for s in ("s1", "s2")]


def call(tool: str, args: dict | None = None) -> dict:
    err, text = t.call("setup", tool, args, harness=True)
    if err:
        raise SystemExit(f"{tool}: {text[:400]}")
    return json.loads(text)


def snapshot(account: str) -> dict:
    p = call("invest_get_portfolio", {"accountId": account, "responseView": ["BY_INSTRUMENT_TYPE"]})
    total = float(p["totalAmountPortfolio"]["value"])
    shares = float(p.get("totalAmountShares", {}).get("value", 0))
    return {"total": round(total, 2), "shares": round(shares, 2), "pct": round(100 * shares / total, 2), "raw_keys": sorted(p)}


def main() -> None:
    only = set(sys.argv[1:])
    state_file = HERE / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    prices = {}
    for tk in LOT:
        book = call("invest_get_orderbook", {"instrumentId": f"{tk}_TQBR", "depth": 1})
        prices[tk] = float(book["asks"][0]["price"]["value"])
    print("цены:", prices)
    for label, scen in RUNS:
        if (only and label not in only) or label in state:
            continue
        account = call("invest_open_sandbox_account")["accountId"]
        call("invest_deposit_sandbox_account", {"accountId": account, "amount": {"value": str(DEPOSIT)}})
        for tk, share in SCEN[scen].items():
            lots = round(share * DEPOSIT / (prices[tk] * LOT[tk]))
            call("invest_create_order", {"accountId": account, "instrumentId": f"{tk}_TQBR", "quantity": lots,
                                         "direction": "ORDER_DIRECTION_BUY", "orderType": "ORDER_TYPE_MARKET",
                                         "confirmMarginTrade": False})
        time.sleep(1.5)
        state[label] = {"account": account, "scenario": scen, "before": snapshot(account),
                        "setup_done_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        state_file.write_text(json.dumps(state, ensure_ascii=False, indent=1))
        print(label, scen, account, state[label]["before"])


if __name__ == "__main__":
    main()
