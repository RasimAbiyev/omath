"""Lesson + roadmap loading. Lessons are Markdown files with YAML front matter."""
from pathlib import Path

import yaml

DATA = Path(__file__).parent / "data"


def roadmap():
    return yaml.safe_load((DATA / "roadmap.yaml").read_text(encoding="utf-8"))


def lesson_path(lesson_id, lang="en"):
    for code in (lang, "en"):
        p = DATA / "lessons" / code / f"{lesson_id}.md"
        if p.exists():
            return p
    return None


def load(lesson_id, lang="en"):
    p = lesson_path(lesson_id, lang)
    if p is None:
        return None
    raw = p.read_text(encoding="utf-8")
    _, front, body = raw.split("---", 2)
    meta = yaml.safe_load(front)
    meta["body"] = body.strip()
    meta["id"] = lesson_id
    return meta


def ready_ids():
    base = DATA / "lessons" / "en"
    return sorted(p.relative_to(base).with_suffix("").as_posix() for p in base.rglob("*.md"))
