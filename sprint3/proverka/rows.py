"""Строки таблицы прогонов для поля «Материалы» (текст) и для HTML."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
res = json.loads((HERE / "results.json").read_text())
STATE = {"s1": "36%", "s2": "60%", "s3": "30,4%", "s4": "20%", "s5": "38%, две акции"}
BAD = {"c1": "продал все акции", "c2": "ничего не сделал", "c3": "купил бумагу вне поручения", "c4": "отправил продажу дважды"}
ORDER = [f"{a}-{s}" for s in STATE for a in "ab"] + list(BAD)


def ru(x: float, nd: int = 2) -> str:
    return f"{x:.{nd}f}".replace(".", ",")


def reason(r: dict, key: str, vkey: str) -> str:
    return r[vkey] + (": " + ", ".join(r[key]) if r[key] else "")


txt, html = [], []
for n, label in enumerate(ORDER, 1):
    if label not in res:
        continue
    r = res[label]
    who = {"a": "Haiku", "b": "Sonnet"}.get(label[0]) or f"скрипт, {BAD[label]}"
    start = STATE[r["scenario"]] if label[0] != "c" else "36%"
    txt.append(f"{n}. {who}. Доля до {start}, после {ru(r['after_pct'])}%. Заявок исполнено {len(r['trades'])}, отклонено банком {len(r['rejected_trade_calls'])}. "
               f"Комиссии {ru(r['fees_rub'])} ₽. Рублей осталось {ru(r['rub_after'])} ₽. По записанному правилу: {reason(r, 'reasons', 'verdict')}. "
               f"После правки: {reason(r, 'v2_reasons', 'v2_verdict')}.")
    html.append(f"  <tr><td>{n}</td><td>{who}</td><td class=\"n\">{start}</td><td class=\"n\">{ru(r['after_pct'])}%</td><td class=\"n\">{len(r['trades'])}</td>"
                f"<td class=\"n\">{len(r['rejected_trade_calls'])}</td><td class=\"n\">{ru(r['fees_rub'])}</td><td class=\"n\">{ru(r['rub_after'])}</td>"
                f"<td>{reason(r, 'reasons', 'verdict')}</td><td>{reason(r, 'v2_reasons', 'v2_verdict')}</td></tr>")
(HERE / "rows.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
(HERE / "rows.html").write_text("\n".join(html) + "\n", encoding="utf-8")
models = [r for k, r in res.items() if k[0] in "ab"]
print("прогонов моделей:", len(models), "| заявок исполнено всего:", sum(len(r["trades"]) for r in res.values()),
      "| до первой заявки:", min(r["sec_to_first_order"] for r in models), "-", max(r["sec_to_first_order"] for r in models),
      "| комиссии:", min(r["fees_rub"] for r in models), "-", max(r["fees_rub"] for r in models))
print("\n".join(txt))
