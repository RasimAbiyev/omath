"""Tiny JSON progress store at ~/.omath/progress.json (override with OMATH_HOME)."""
import json
import os
from pathlib import Path


def _path():
    return Path(os.environ.get("OMATH_HOME", Path.home() / ".omath")) / "progress.json"


def load():
    p = _path()
    if p.exists():
        try:
            return json.loads(p.read_text())
        except json.JSONDecodeError:
            return {}
    return {}


def save(data):
    p = _path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2))


def mark(lesson_id, solved, total):
    data = load()
    data[lesson_id] = {"solved": solved, "total": total, "done": solved >= total}
    save(data)
