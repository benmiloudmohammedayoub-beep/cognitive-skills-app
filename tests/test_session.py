import pytest
from engine.session import build_session
from generator import GENERATORS

SKILLS = set(GENERATORS)


def test_session_has_15_questions():
    assert len(build_session(seed=1)) == 15


def test_skills_are_balanced():
    for seed in range(20):
        session = build_session(seed=seed)
        counts = sorted(sum(q.skill == s for q in session) for s in SKILLS)
        assert counts == [1] + [2] * 7


def test_each_round_has_five_different_skills():
    session = build_session(seed=1)
    for start in range(0, 15, 5):
        round_skills = [q.skill for q in session[start:start + 5]]
        assert len(set(round_skills)) == 5


def test_difficulty_rises_each_round():
    session = build_session(seed=1, base_difficulty=2)
    levels = [session[start].difficulty for start in (0, 5, 10)]
    assert levels == [1, 2, 3]


def test_same_seed_same_session():
    assert build_session(seed=7) == build_session(seed=7)


def test_different_seeds_differ():
    a = [q.seed for q in build_session(seed=1)]
    b = [q.seed for q in build_session(seed=2)]
    assert a != b


def test_difficulty_is_clamped():
    low = build_session(seed=1, base_difficulty=1)
    high = build_session(seed=1, base_difficulty=5)
    assert [low[i].difficulty for i in (0, 5, 10)] == [1, 1, 2]
    assert [high[i].difficulty for i in (0, 5, 10)] == [4, 5, 5]


def test_invalid_base_difficulty_rejected():
    with pytest.raises(ValueError):
        build_session(seed=1, base_difficulty=0)


def test_custom_number_of_rounds():
    assert len(build_session(seed=1, rounds=5)) == 25


def test_skills_can_be_restricted():
    only = ["memory", "pattern", "stroop", "observation", "reaction"]
    session = build_session(seed=1, skills=only)
    assert len(session) == 15
    for start in range(0, 15, 5):
        assert {q.skill for q in session[start:start + 5]} == set(only)


def test_too_many_per_round_rejected():
    with pytest.raises(ValueError):
        build_session(seed=1, per_round=9)


def test_unknown_skill_in_pool_rejected():
    with pytest.raises(ValueError):
        build_session(seed=1, skills=["magic"])