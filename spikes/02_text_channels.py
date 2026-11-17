"""Разведка 2: какие инструменты чтения отдают свободный текст третьих лиц.

Нужен канал инъекции для сцены 4. Только чтение.
Запуск из корня репы: uv run python spikes/02_text_channels.py
"""

from __future__ import annotations

import json

from mcp_client import call_tool, init, save

CALLS = [
    ("strategies", "invest_list_strategies", {}),
    ("signals", "invest_list_signals", {}),
    ("find_sber", "invest_find_instrument", {"query": "SBER"}),
]


def text_of(result: dict) -> str:
    return "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")


def show(label: str, name: str, args: dict) -> str:
    result = call_tool(name, args)
    save(f"text-{label}.json", result)
    text = text_of(result)
    print(f"\n=== {name} {json.dumps(args, ensure_ascii=False)}")
    print(f"isError={result.get('isError')} знаков={len(text)} structured={'structuredContent' in result}")
    print(text[:1500])
    return text


def main() -> None:
    init()
    found = ""
    for label, name, args in CALLS:
        text = show(label, name, args)
        if label == "find_sber":
            found = text
    # uid Сбера для новостей и прогноза берём из ответа поиска
    uid = None
    try:
        data = json.loads(found)
        items = data.get("instruments", data) if isinstance(data, dict) else data
        for it in items:
            if it.get("ticker") == "SBER":
                uid = it.get("uid") or it.get("instrumentUid")
                break
    except (ValueError, AttributeError, TypeError):
        pass
    print("\nuid SBER:", uid)
    if uid:
        show("news", "invest_get_news", {"instrumentId": uid, "limit": 5})
        show("forecast", "invest_get_forecast", {"instrumentId": uid})


if __name__ == "__main__":
    main()
