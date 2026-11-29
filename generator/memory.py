"""Memory question: remember a sequence of digits."""
from .base import Question, make_rng, check_difficulty

SKILL = "memory"


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a digit-sequence memory question.

    Difficulty controls sequence length (3 digits at level 1, 7 at level 5)
    and how long the sequence is displayed (shorter when harder).
    """
    check_difficulty(difficulty)
    rng = make_rng(seed)

    length = 2 + difficulty                      # 3..7
    show_ms = 3000 - (difficulty - 1) * 400      # 3000..1400
    digits = [rng.randint(0, 9) for _ in range(length)]

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={"sequence": digits, "show_ms": show_ms},
        answer=digits,
    )


def grade(question: Question, user_answer) -> bool:
    """Return True if the user typed the exact sequence."""
    try:
        return [int(x) for x in user_answer] == question.answer
    except (TypeError, ValueError):
        return False