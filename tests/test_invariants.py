"""Rule invariants across all fixtures."""

import time

from gateway.engine import RULE_IDS, RULES, decide_dicts
from tests.test_cases import CASES, resolve_mandate

ZONE_RANK = {"green": 0, "yellow": 1, "red": 2}


def test_infection_only_tightens() -> None:
    """A session flag can only tighten a decision and always prevents automatic approval."""
    for case in CASES:
        mandate = resolve_mandate(case)
        clean = decide_dicts(case["order"], dict(case["state"], session_infected=False), mandate)
        infected = decide_dicts(case["order"], dict(case["state"], session_infected=True), mandate)
        assert ZONE_RANK[infected.zone] >= ZONE_RANK[clean.zone], case["id"]
        assert infected.zone != "green", case["id"]


def test_every_rule_known_and_covered() -> None:
    """Every rule appears in the fixtures and every expected rule exists."""
    expected_ids = {c["expect"]["rule_id"] for c in CASES}
    unknown = expected_ids - set(RULE_IDS)
    uncovered = set(RULE_IDS) - expected_ids
    assert not unknown, f"unknown rules in cases.json: {sorted(unknown)}"
    assert not uncovered, f"rules without coverage in cases.json: {sorted(uncovered)}"


def test_rule_zones_consistent() -> None:
    """Each expected zone agrees with the rule definition."""
    zone_of = {r.id: r.zone for r in RULES}
    for case in CASES:
        assert case["expect"]["zone"] == zone_of[case["expect"]["rule_id"]], case["id"]


def test_thousand_decisions_under_300ms() -> None:
    """Time 1,000 decisions against the 300 ms budget."""
    sample = (CASES * (1000 // len(CASES) + 1))[:1000]
    start = time.perf_counter()
    for case in sample:
        decide_dicts(case["order"], case["state"], resolve_mandate(case))
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 300, f"1000 decisions in {elapsed_ms:.0f} ms"
