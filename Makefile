.PHONY: sync check scenes

sync:
	uv sync

check:
	uv run pytest

scenes:
	uv run python scenes/run.py
