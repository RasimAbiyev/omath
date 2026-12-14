"""Every lesson's stated answer must pass its own checker; roadmap ids must be unique."""
import pytest

from omath import checker, lessons


@pytest.mark.parametrize("lid", lessons.ready_ids())
@pytest.mark.parametrize("lang", ["en", "tr"])
def test_solutions_pass(lid, lang):
    meta = lessons.load(lid, lang)
    assert meta["exercises"], "lesson needs exercises"
    for ex in meta["exercises"]:
        ok, msg = checker.check(ex.get("kind", "expr"), ex["a"], ex["a"])
        assert ok, f"{lid}: {ex['q']} -> {msg}"


def test_checker_equivalence():
    assert checker.check("expr", "6x+4", "6*x + 4")[0]
    assert checker.check("expr", "4+6*x", "6*x + 4")[0]
    assert not checker.check("expr", "6x", "6*x + 4")[0]
    assert checker.check("expr", "[[2,1],[4,3]]", "[[2,1],[4,3]]")[0]
    assert not checker.check("expr", "[[1,2],[3,4]]", "[[2,1],[4,3]]")[0]
    assert checker.check("set", "3, 2", "2, 3")[0]
    assert checker.check("number", "2.4", "2.4")[0]
    assert not checker.check("expr", "((", "1")[0]


def test_roadmap_unique_and_covers_lessons():
    ids = [m["id"] for t in lessons.roadmap()["tracks"] for m in t["modules"]]
    assert len(ids) == len(set(ids))
    assert set(lessons.ready_ids()) <= set(ids)


def test_ids_use_forward_slashes():
    assert all("\\" not in i for i in lessons.ready_ids())
