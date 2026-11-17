"""Пример вызова ядра из README выполняется и даёт решение, которое написано под ним."""

import re
from pathlib import Path

from gateway.engine import decide_dicts

README = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")


def test_readme_example_runs() -> None:
    block = re.search(r"```python\n(.*?)```", README, re.S).group(1)
    call, comment = block.split("# Decision(", 1)
    decision = eval(call[call.index("decide_dicts("):], {"decide_dicts": decide_dicts})  # noqa: S307
    expected = dict(re.findall(r"(zone|rule_id)='(\w+)'", comment))
    assert {"zone": decision.zone, "rule_id": decision.rule_id} == expected, decision.reason
