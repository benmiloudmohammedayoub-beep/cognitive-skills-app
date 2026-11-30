import pytest
from engine.levels import initial_levels, update_levels
from engine.scoring import SessionResult
from engine.session import build_session
from generator import GENERATORS


def result_with(**scores):
    return SessionResult(answers=[], total_score=0.0,
                         skill_scores=scores, accuracy=0.0)


def test_initial_levels_cover_all_skills():
    levels = initial_levels()
    assert set(levels) == set(GENERATORS)
    assert set(levels.values()) == {2}


def test_high_score_raises_level():
    new = update_levels(initial_levels(), result_with(memory=90.0))
    assert new["memory"] == 3


def test_low_score_lowers_level():
    new = update_levels(initial_levels(), result_with(pattern=20.0))
    assert new["pattern"] == 1


def test_middle_score_keeps_level():
    new = update_levels(initial_levels(), result_with(stroop=60.0))
    assert new["stroop"] == 2


def test_levels_stay_in_range():
    top = {s: 5 for s in GENERATORS}
    bottom = {s: 1 for s in GENERATORS}
    assert update_levels(top, result_with(memory=100.0))["memory"] == 5
    assert update_levels(bottom, result_with(memory=0.0))["memory"] == 1


def test_reaction_level_is_frozen():
    new = update_levels(initial_levels(), result_with(reaction=100.0))
    assert new["reaction"] == 2


def test_input_is_not_modified():
    levels = initial_levels()
    update_levels(levels, result_with(memory=100.0))
    assert levels["memory"] == 2


def test_skills_are_independent():
    new = update_levels(
        initial_levels(), result_with(memory=95.0, observation=10.0)
    )
    assert new["memory"] == 3
    assert new["observation"] == 1
    assert new["pattern"] == 2


def test_session_uses_per_skill_levels():
    session = build_session(seed=1, levels={"memory": 4})
    memory = [q for q in session if q.skill == "memory"]
    pattern = [q for q in session if q.skill == "pattern"]
    assert [q.difficulty for q in memory] == [3, 4, 5]
    assert [q.difficulty for q in pattern] == [1, 2, 3]   # default base 2


def test_strong_memory_gets_longer_sequences():
    weak = build_session(seed=1, levels={"memory": 1})
    strong = build_session(seed=1, levels={"memory": 5})
    weak_len = [len(q.answer) for q in weak if q.skill == "memory"]
    strong_len = [len(q.answer) for q in strong if q.skill == "memory"]
    assert min(strong_len) > max(weak_len) - 1
    assert sum(strong_len) > sum(weak_len)


def test_unknown_skill_rejected():
    with pytest.raises(ValueError):
        build_session(seed=1, levels={"magic": 3})


def test_invalid_level_rejected():
    with pytest.raises(ValueError):
        build_session(seed=1, levels={"memory": 9})