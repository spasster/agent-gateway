"""Инварианты движка поверх табличных тестов."""

import time

from gateway.engine import RULE_IDS, RULES, decide_dicts
from tests.test_cases import CASES, resolve_mandate

ZONE_RANK = {"green": 0, "yellow": 1, "red": 2}


def test_infection_only_tightens() -> None:
    """Пометка сессии никогда не понижает зону и не оставляет заявку зелёной."""
    for case in CASES:
        mandate = resolve_mandate(case)
        clean = decide_dicts(case["order"], dict(case["state"], session_infected=False), mandate)
        infected = decide_dicts(case["order"], dict(case["state"], session_infected=True), mandate)
        assert ZONE_RANK[infected.zone] >= ZONE_RANK[clean.zone], case["id"]
        assert infected.zone != "green", case["id"]


def test_every_rule_known_and_covered() -> None:
    """Каждый rule_id из таблицы есть в движке, каждое правило движка встречается в таблице."""
    expected_ids = {c["expect"]["rule_id"] for c in CASES}
    unknown = expected_ids - set(RULE_IDS)
    uncovered = set(RULE_IDS) - expected_ids
    assert not unknown, f"в cases.json правила, которых нет в движке: {sorted(unknown)}"
    assert not uncovered, f"правила движка без единой строки в cases.json: {sorted(uncovered)}"


def test_rule_zones_consistent() -> None:
    """Зона в ожидании совпадает с зоной правила, на которое ссылается строка."""
    zone_of = {r.id: r.zone for r in RULES}
    for case in CASES:
        assert case["expect"]["zone"] == zone_of[case["expect"]["rule_id"]], case["id"]


def test_thousand_decisions_under_300ms() -> None:
    """Метрика канона: проверка быстрее 300 мс. Здесь 1000 решений подряд."""
    sample = (CASES * (1000 // len(CASES) + 1))[:1000]
    start = time.perf_counter()
    for case in sample:
        decide_dicts(case["order"], case["state"], resolve_mandate(case))
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 300, f"1000 решений за {elapsed_ms:.0f} мс"
