"""Stroop question: pick the INK color, not the word."""
from .base import Question, make_rng, check_difficulty

SKILL = "stroop"

COLORS = ["red", "blue", "green", "yellow", "purple", "orange"]


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a Stroop question.

    The word names one color but is printed in another. The correct answer
    is the printed (ink) color. More colors to choose from at higher levels.
    At level 1 the word and ink sometimes match; from level 2 upward
    they always conflict.
    """
    check_difficulty(difficulty)
    rng = make_rng(seed)

    n_options = min(2 + difficulty, len(COLORS))     # 3..6
    options = rng.sample(COLORS, n_options)

    ink = rng.choice(options)
    if difficulty == 1 and rng.random() < 0.5:
        word = ink                                   # no conflict (level 1 only)
    else:
        word = rng.choice([c for c in options if c != ink])

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={"word": word, "ink": ink, "options": options},
        answer=ink,
    )


def grade(question: Question, user_answer) -> bool:
    """Return True if the chosen color matches the ink color."""
    return str(user_answer).lower() == question.answer