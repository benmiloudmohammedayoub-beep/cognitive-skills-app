import pytest
from engine.scoring import Submission, score_session, TIME_LIMIT_MS
from engine.session import build_session
from generator import generate

WRONG = "not-an-answer"   # wrong for every skill


def fast_correct(q):
    """A correct, fast submission for any question."""
    if q.skill == "reaction":
        return Submission(answer=100, response_ms=100)
    return Submission(answer=q.answer, response_ms=0)


def test_perfect_session():
    session = build_session(seed=1)
    result = score_session(session, [fast_correct(q) for q in session])
    assert result.accuracy == 100.0
    assert result.mistakes == []
    assert result.total_score > 90


def test_no_answers_scores_zero():
    session = build_session(seed=1)
    result = score_session(session, [Submission() for _ in session])
    assert result.total_score == 0.0
    assert result.accuracy == 0.0
    assert len(result.mistakes) == 15


def test_all_wrong_lists_correct_answers():
    session = build_session(seed=1)
    subs = [Submission(answer=WRONG, response_ms=500) for _ in session]
    result = score_session(session, subs)
    assert result.total_score == 0.0
    assert len(result.mistakes) == 15
    for mistake, q in zip(result.mistakes, session):
        assert mistake.correct_answer == q.answer
        assert mistake.user_answer == WRONG


def test_instant_correct_answer_gets_100():
    q = generate("pattern", seed=1, difficulty=1)
    result = score_session([q], [Submission(q.answer, 0)])
    assert result.total_score == 100.0


def test_half_time_gets_85():
    q = generate("pattern", seed=1, difficulty=1)
    result = score_session([q], [Submission(q.answer, TIME_LIMIT_MS / 2)])
    assert result.total_score == 85.0


def test_slow_correct_answer_keeps_base_points():
    q = generate("pattern", seed=1, difficulty=1)
    for ms in (TIME_LIMIT_MS, 40_000, None):
        result = score_session([q], [Submission(q.answer, ms)])
        assert result.total_score == 70.0


def test_reaction_uses_its_own_time():
    q = generate("reaction", seed=1, difficulty=1)     # limit is 1000 ms
    result = score_session([q], [Submission(answer=500, response_ms=None)])
    assert result.total_score == 85.0


def test_reaction_out_of_range_scores_zero():
    q = generate("reaction", seed=1, difficulty=1)
    for ms in (50, 5000, None):                        # too early, too slow, none
        result = score_session([q], [Submission(answer=ms, response_ms=ms)])
        assert result.total_score == 0.0


def test_skill_scores_are_separate():
    session = build_session(seed=1)
    subs = [
        Submission(q.answer, 0) if q.skill == "pattern" else Submission()
        for q in session
    ]
    result = score_session(session, subs)
    assert result.skill_scores["pattern"] == 100.0
    assert result.skill_scores["memory"] == 0.0


def test_total_is_average_of_questions():
    q1 = generate("pattern", seed=1, difficulty=1)
    q2 = generate("pattern", seed=2, difficulty=1)
    result = score_session(
        [q1, q2],
        [Submission(q1.answer, 0), Submission(WRONG, 0)],
    )
    assert result.total_score == 50.0
    assert result.accuracy == 50.0


def test_length_mismatch_rejected():
    q = generate("pattern", seed=1, difficulty=1)
    with pytest.raises(ValueError):
        score_session([q], [])


def test_empty_session():
    result = score_session([], [])
    assert result.total_score == 0.0
    assert result.answers == []
    assert result.skill_scores == {}