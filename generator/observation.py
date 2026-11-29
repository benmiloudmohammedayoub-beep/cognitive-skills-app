"""Observation question: find the odd symbol out in a grid."""
from .base import Question, make_rng, check_difficulty

SKILL = "observation"

# Pairs of symbols that look alike. Used at higher levels.
SIMILAR_PAIRS = [("O", "Q"), ("E", "F"), ("b", "d"), ("p", "q"), ("M", "N"), ("6", "9")]
# Pairs that are easy to tell apart. Used at low levels.
DIFFERENT_PAIRS = [("O", "X"), ("A", "K"), ("2", "7"), ("L", "S")]


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a grid with one different symbol.

    Difficulty controls grid size (3x3 up to 7x7) and how similar the
    odd symbol looks to the others.
    """
    check_difficulty(difficulty)
    rng = make_rng(seed)

    size = 2 + difficulty                        # 3..7
    pairs = DIFFERENT_PAIRS if difficulty <= 2 else SIMILAR_PAIRS
    common, odd = rng.choice(pairs)
    if rng.random() < 0.5:
        common, odd = odd, common

    total = size * size
    odd_index = rng.randrange(total)
    grid = [odd if i == odd_index else common for i in range(total)]

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={"grid": grid, "size": size},
        answer=odd_index,
    )


def grade(question: Question, user_answer) -> bool:
    """Return True if the tapped cell index is the odd symbol."""
    try:
        return int(user_answer) == question.answer
    except (TypeError, ValueError):
        return False