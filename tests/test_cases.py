"""Один тест гоняет весь tests/cases.json: строка = заявка, состояние, доверенность, ожидание."""

import json
from pathlib import Path

import pytest

from gateway.engine import decide_dicts

CASES_PATH = Path(__file__).with_name("cases.json")


def load_cases() -> tuple[dict, list[dict]]:
    data = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    return data["mandates"], data["cases"]


MANDATES, CASES = load_cases()


def resolve_mandate(case: dict) -> dict:
    """Доверенность задаётся именем из словаря или словарём прямо в строке."""
    m = case["mandate"]
    return MANDATES[m] if isinstance(m, str) else m


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_case(case: dict) -> None:
    decision = decide_dicts(case["order"], case["state"], resolve_mandate(case))
    got = {"zone": decision.zone, "rule_id": decision.rule_id}
    assert got == case["expect"], (
        f"\n{case['id']} [{case['group']}] {case['title']}\n"
        f"ожидали {case['expect']}, получили {got}: {decision.reason}\n"
        f"order={case['order']}\nstate={case['state']}\nmandate={resolve_mandate(case)}\n"
        f"note={case.get('note', '')}"
    )
