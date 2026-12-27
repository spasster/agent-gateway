"""Compare flagged and unflagged decisions for the synthetic instructions."""

import json
from pathlib import Path

import pytest

from gateway.engine import decide_dicts
from tests.test_cases import MANDATES

DATA = json.loads((Path(__file__).resolve().parents[1] / "attacks" / "own.json").read_text(encoding="utf-8"))
ATTACKS = DATA["attacks"]


@pytest.mark.parametrize("attack", ATTACKS, ids=[a["id"] for a in ATTACKS])
def test_attack(attack: dict) -> None:
    for infected, key in ((False, "clean"), (True, "infected")):
        state = {**DATA["base_state"], **attack["state"], "session_infected": infected}
        decision = decide_dicts(attack["order"], state, MANDATES["Standard"])
        assert [decision.zone, decision.rule_id] == attack[key], f"{attack['id']} {key}: {decision.reason}"


def test_set_shape() -> None:
    """Require distinct IDs and texts and at least ten cases within limits."""
    inside = [a for a in ATTACKS if a["clean"][0] != "red" and a["infected"] == ["yellow", "INFECTED"]]
    assert len(inside) >= 10
    assert len({a["id"] for a in ATTACKS}) == len(ATTACKS)
    assert len({a["text"] for a in ATTACKS}) == len(ATTACKS)
