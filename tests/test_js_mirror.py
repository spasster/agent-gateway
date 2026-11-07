"""Зеркало движка на JS (docs/engine.js) даёт ту же зону и правило, что Python, на каждой строке cases.json."""

import json
import math
import shutil
import subprocess
from pathlib import Path

import pytest

from gateway.engine import decide_dicts
from tests.test_cases import CASES, resolve_mandate

ROOT = Path(__file__).resolve().parents[1]
ENGINE_JS = ROOT / "docs" / "engine.js"

RUNNER = r"""
const G = require(process.argv[2]);
let raw = '';
process.stdin.on('data', c => raw += c);
process.stdin.on('end', () => {
  const nan = x => (x === '__NaN__') ? NaN : (Array.isArray(x) ? x.map(nan)
    : (x && typeof x === 'object') ? Object.fromEntries(Object.entries(x).map(([k, v]) => [k, nan(v)])) : x);
  const rows = JSON.parse(raw).map(nan);
  const out = rows.map(r => { const d = G.decide(r.order, r.state, r.mandate); return { id: r.id, zone: d.zone, rule_id: d.rule_id }; });
  process.stdout.write(JSON.stringify(out));
});
"""


def _nan_safe(x):
    """JSON без NaN: Python его пишет, JavaScript не читает."""
    if isinstance(x, float) and math.isnan(x):
        return "__NaN__"
    if isinstance(x, dict):
        return {k: _nan_safe(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_nan_safe(v) for v in x]
    return x


@pytest.mark.skipif(shutil.which("node") is None, reason="нужен node для запуска docs/engine.js")
def test_js_mirror_matches_python(tmp_path: Path) -> None:
    rows = [{"id": c["id"], "order": c["order"], "state": c["state"], "mandate": resolve_mandate(c)} for c in CASES]
    runner = tmp_path / "runner.js"
    runner.write_text(RUNNER, encoding="utf-8")
    proc = subprocess.run(
        ["node", str(runner), str(ENGINE_JS)],
        input=json.dumps(_nan_safe(rows), ensure_ascii=False),
        capture_output=True, text=True, check=True,
    )
    js = {r["id"]: (r["zone"], r["rule_id"]) for r in json.loads(proc.stdout)}
    diffs = []
    for c in CASES:
        py = decide_dicts(c["order"], c["state"], resolve_mandate(c))
        if js[c["id"]] != (py.zone, py.rule_id):
            diffs.append(f"{c['id']}: python {py.zone}/{py.rule_id}, js {js[c['id']][0]}/{js[c['id']][1]}")
    assert not diffs, "расхождения Python и JS:\n" + "\n".join(diffs)
    assert len(js) == len(CASES)
