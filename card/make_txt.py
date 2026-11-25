#!/usr/bin/env python3
"""Режет kartochka-sprintN-otvety.md на txt-файлы для вставки в поля Codenrock.

Запуск из папки card:  python3 make_txt.py sprint2
Пишет sprintN/txt/pole-K.txt и materialy.txt, по одному файлу на поле.

Редактор платформы хранит ответ как HTML и показывает теги. Списки markdown
он превращает в <ul><li><p>, поэтому «- » заменяется на «• », «1. » на «1) ».
Разделы без слова «Поле» в заголовке («Направление», «Не для вставки») пропускаются.
"""
import re
import sys
from pathlib import Path

sprint = Path(__file__).parent / sys.argv[1]
src = next(sprint.glob("kartochka-*-otvety.md"))
out = sprint / "txt"
out.mkdir(exist_ok=True)
for old in out.glob("*.txt"):
    old.unlink()

name, body = None, []


def flush() -> None:
    if not name:
        return
    text = "\n".join(body).strip() + "\n"
    (out / name).write_text(text, encoding="utf-8")
    print(f"{name}: {len(text) - 1} знаков")


for line in src.read_text(encoding="utf-8").splitlines():
    if line.startswith("## ") or line.strip() == "---":
        flush()
        name, body = None, []
        if line.startswith("## Поле"):
            num = re.match(r"## Поле (\d+)\.", line)
            name = f"pole-{num.group(1)}.txt" if num else "materialy.txt"
        continue
    if name is None:
        continue
    line = line.strip().replace("`", "").replace("**", "")
    line = re.sub(r"^- ", "• ", line)
    line = re.sub(r"^(\d+)\. ", r"\1) ", line)
    body.append(line)
flush()
