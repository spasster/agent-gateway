"""Закрывает счета песочницы, которые открывал setup.py. Чужой счёт (открыт 14.11) не трогает."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent"))
import t  # noqa: E402

state_file = HERE / "state.json"
state = json.loads(state_file.read_text())
for label in sys.argv[1:]:
    st = state[label]
    if st.get("closed"):
        continue
    err, text = t.call("setup", "invest_close_sandbox_account", {"accountId": st["account"]}, harness=True)
    print(label, st["account"], "ОШИБКА" if err else "закрыт", text[:120])
    st["closed"] = not err
state_file.write_text(json.dumps(state, ensure_ascii=False, indent=1))
