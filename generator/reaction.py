"""Reaction-time question: tap as soon as the signal appears."""
from .base import Question, make_rng, check_difficulty

SKILL = "reaction"
SHAPES = ["circle", "square", "triangle"]


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a reaction-time trial.

    The delay before the signal is random, so students cannot anticipate it.
    From level 3 upward, decoy shapes appear and the student must react
    only to the target shape. The time limit gets stricter with difficulty.
    """
    check_difficulty(difficulty)
    rng = make_rng(seed)

    delay_ms = rng.randint(1000, 4000)
    target = rng.choice(SHAPES)
    decoys = [s for s in SHAPES if s != target] if difficulty >= 3 else []

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={"delay_ms": delay_ms, "target": target, "decoys": decoys},
        answer={"max_good_ms": 1000 - (difficulty - 1) * 120},   # 1000..520
    )


def grade(question: Question, user_answer) -> bool:
    """user_answer is the measured reaction time in ms.

    Returns True if the reaction was fast enough for this difficulty.
    Reactions under 100 ms are rejected as anticipation (guessing).
    """
    try:
        ms = float(user_answer)
    except (TypeError, ValueError):
        return False
    return 100 <= ms <= question.answer["max_good_ms"]