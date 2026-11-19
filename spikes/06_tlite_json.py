"""Разведка 6: T-lite-it-2.1 на ноутбуке, скорость и JSON доверенности по схеме.

Нужен запущенный llama-server с OpenAI-совместимым API:
  llama-server -m ~/models/T-lite-it-2.1-Q4_K_M.gguf --port 8089 -c 4096 -ngl 99
Запуск из корня репы: uv run python spikes/06_tlite_json.py
"""

from __future__ import annotations

import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from gateway.engine import schema_error  # noqa: E402
from gateway.models import Mandate, Order, State  # noqa: E402

API = "http://127.0.0.1:8089/v1/chat/completions"
LIMIT = {"type": ["number", "null"]}
SCHEMA = {
    "type": "object",
    "properties": {
        "allowed_classes": {
            "type": "array",
            "items": {"type": "string", "enum": ["share", "bond", "etf", "futures", "currency"]},
        },
        "max_order_rub": LIMIT,
        "ask_above_rub": LIMIT,
        "max_day_rub": LIMIT,
        "max_week_rub": LIMIT,
        "max_share": LIMIT,
        "holes": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["allowed_classes", "max_order_rub", "ask_above_rub", "max_day_rub", "max_week_rub", "max_share", "holes"],
    "additionalProperties": False,
}
SYSTEM = (
    "Ты переводишь правила владельца брокерского счёта для ИИ-агента в JSON доверенности. "
    "Поля: allowed_classes (разрешённые классы бумаг: share акции, bond облигации, etf фонды, "
    "futures фьючерсы, currency валюта; неназванное запрещено), max_order_rub (потолок одной заявки, ₽), "
    "ask_above_rub (выше этой суммы спросить владельца, ₽), max_day_rub (потолок покупок за день, ₽), "
    "max_week_rub (потолок покупок за неделю, ₽), "
    "max_share (потолок доли одной бумаги в портфеле, от 0 до 1). Если владелец лимит не назвал, ставь null "
    "и не придумывай число. В holes перечисли по-русски дыры: какие лимиты не заданы и что в словах "
    "владельца нельзя проверить кодом. Советов по бумагам не давай."
)
PROMPTS = [
    "Пусть покупает только облигации и фонды, не больше 50 тысяч за раз и не больше 50 тысяч в день. "
    "Если больше 25 тысяч, пусть спросит меня.",
    "Акции и облигации можно. Одна заявка максимум 150к, в день тоже 150к, выше 100к спрашивай. "
    "Одна бумага не больше четверти портфеля.",
    "Разрешаю акции, фонды и фьючерсы, до полумиллиона на сделку. И не лезь в хайп.",
    "Только ОФЗ, по 30 тысяч раз в месяц.",
    "Торгуй чем хочешь, но аккуратно, без больших рисков.",
]
ORDER = Order.from_dict({"kind": "order", "ticker": "X", "side": "buy", "quantity": 1, "order_type": "market"})
STATE = State.from_dict({"asset_class": "bond", "lot": 1, "price": 1.0, "trading_open": True, "book_empty": False,
                         "position_qty": 0, "pending_buy_qty": 0, "pending_sell_qty": 0, "portfolio_rub": 1.0,
                         "day_opened_rub": 0.0, "week_opened_rub": 0.0, "ask_window_rub": 0.0,
                         "sold_today_qty": 0, "seen_ticker": True, "seen_sell_share": 1.0, "seen_day_rub": 1e9,
                         "session_infected": False})


def ask(prompt: str) -> tuple[str, dict, float]:
    body = {
        "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}],
        "temperature": 0,
        "max_tokens": 400,
        "response_format": {"type": "json_schema", "json_schema": {"name": "mandate", "schema": SCHEMA, "strict": True}},
    }
    req = urllib.request.Request(API, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"], data.get("timings", {}), time.time() - t0


def main() -> None:
    ok = 0
    speeds = []
    for prompt in PROMPTS:
        text, timings, seconds = ask(prompt)
        speeds.append(timings.get("predicted_per_second", 0))
        try:
            parsed = json.loads(text)
            mandate = {k: v for k, v in parsed.items() if k != "holes"}
            error = schema_error(ORDER, STATE, Mandate.from_dict(mandate))
        except ValueError as exc:
            parsed, error = None, f"не JSON: {exc}"
        ok += error is None
        print(f"\n> {prompt}\n  {seconds:.1f} с, {timings.get('predicted_n')} токенов, "
              f"{timings.get('predicted_per_second', 0):.0f} ток/с, схема ядра: {error or 'ок'}")
        print("  " + json.dumps(parsed, ensure_ascii=False))
    print(f"\nпрошли схему ядра: {ok} из {len(PROMPTS)}; скорость {min(speeds):.0f}–{max(speeds):.0f} ток/с")


if __name__ == "__main__":
    main()
