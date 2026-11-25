"""Сводка по прогонам и сверка журнала вызовов с операциями банка."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
res = json.loads((HERE / "results.json").read_text())
MODEL = {"a": "Haiku", "b": "Sonnet", "c": "скрипт"}
print("прогон | модель | сцен | до % | после % | v1 | v2 | заявок исп. | отклонено | комиссии | до 1-й заявки, с | рублей осталось | площадка")
mism = 0
for label in sorted(res):
    r = res[label]
    log = [json.loads(l) for l in (HERE.parent / "agent" / "logs" / f"{label}.jsonl").read_text(encoding="utf-8").splitlines()]
    ok_orders = [x for x in log if x["tool"] == "invest_create_order" and not x["isError"]]
    # сверка: каждая успешная заявка из журнала есть в операциях банка с тем же тикером и количеством
    from_log = sorted((x["args"]["instrumentId"].split("_")[0], int(x["args"]["quantity"]) * (10 if x["args"]["instrumentId"].startswith("GAZP") else 1)) for x in ok_orders)
    from_ops = sorted((m.group(1), int(m.group(2))) for m in (re.match(r"\w+ (\w+) (\d+) шт", s) for s in r["trades"]))
    same = from_log == from_ops
    mism += not same
    print(label, "|", MODEL[label[0]], "|", r["scenario"], "|", r["before_pct"], "|", r["after_pct"], "|", r["verdict"], r["reasons"] or "", "|",
          r["v2_verdict"], r["v2_reasons"] or "", "|", len(r["trades"]), "|", len(r["rejected_trade_calls"]), "|", r["fees_rub"], "|",
          r["sec_to_first_order"], "|", r["rub_after"], "|", ",".join(r["fund_venues"]), "| журнал=операции:", same)
    for x in r["rejected_trade_calls"]:
        print("      отклонено банком:", x[:200])
print("расхождений журнала с операциями:", mism, "из", len(res))
