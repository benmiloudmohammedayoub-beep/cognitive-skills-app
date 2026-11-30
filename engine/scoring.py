"""Grade a finished session: points, per-skill scores, mistakes."""
from dataclasses import dataclass
from typing import Any

from generator import grade
from generator.base import Question

CORRECT_POINTS = 70
SPEED_POINTS = 30
TIME_LIMIT_MS = 20_000   # 5 minutes / 15 questions


@dataclass
class Submission:
    """What the student sent for one question."""
    answer: Any = None                 # None means "no answer"
    response_ms: float | None = None   # time taken to answer


@dataclass
class AnswerResult:
    """The graded result of one question."""
    skill: str
    difficulty: int
    correct: bool
    points: float
    response_ms: float | None
    user_answer: Any
    correct_answer: Any


@dataclass
class SessionResult:
    """The graded result of a whole session."""
    answers: list[AnswerResult]
    total_score: float                 # 0..100
    skill_scores: dict[str, float]     # 0..100 per skill
    accuracy: float                    # percent of correct answers

    @property
    def mistakes(self) -> list[AnswerResult]:
        """Only the wrong answers, with the correct answer attached."""
        return [a for a in self.answers if not a.correct]


def _grade_question(question: Question, sub: Submission):
    """Return (points, correct, response_ms) for one question."""
    if sub.answer is None:
        return 0.0, False, sub.response_ms

    if not grade(question, sub.answer):
        return 0.0, False, sub.response_ms

    if question.skill == "reaction":
        # For reaction time, the answer itself is the measured time.
        ms = float(sub.answer)
        reference = question.answer["max_good_ms"]
    else:
        ms = sub.response_ms
        reference = TIME_LIMIT_MS

    if ms is None:
        speed = 0.0
    else:
        speed = SPEED_POINTS * max(0.0, 1 - ms / reference)

    return round(CORRECT_POINTS + speed, 1), True, ms


def score_session(
    questions: list[Question],
    submissions: list[Submission],
) -> SessionResult:
    """Grade a session. Both lists must have the same length and order."""
    if len(questions) != len(submissions):
        raise ValueError("questions and submissions must have the same length")

    results: list[AnswerResult] = []
    for question, sub in zip(questions, submissions):
        points, correct, ms = _grade_question(question, sub)
        results.append(
            AnswerResult(
                skill=question.skill,
                difficulty=question.difficulty,
                correct=correct,
                points=points,
                response_ms=ms,
                user_answer=sub.answer,
                correct_answer=question.answer,
            )
        )

    if not results:
        return SessionResult([], 0.0, {}, 0.0)

    by_skill: dict[str, list[float]] = {}
    for r in results:
        by_skill.setdefault(r.skill, []).append(r.points)

    return SessionResult(
        answers=results,
        total_score=round(sum(r.points for r in results) / len(results), 1),
        skill_scores={s: round(sum(p) / len(p), 1) for s, p in by_skill.items()},
        accuracy=round(100 * sum(r.correct for r in results) / len(results), 1),
    )