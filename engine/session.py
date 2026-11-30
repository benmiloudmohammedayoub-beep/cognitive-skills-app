"""Build a test session: a balanced, ordered list of questions."""
from generator import GENERATORS, generate
from generator.base import (
    Question,
    make_rng,
    check_difficulty,
    MIN_DIFFICULTY,
    MAX_DIFFICULTY,
)

QUESTIONS_PER_SKILL = 3


def build_session(
    seed: int,
    base_difficulty: int = 2,
    per_skill: int = QUESTIONS_PER_SKILL,
) -> list[Question]:
    """Build a full test session.

    The session has `per_skill` rounds. Each round contains one question
    of every skill, in random order. Difficulty rises by one level each
    round, starting at `base_difficulty - 1` and clamped to 1..5.

    The same seed always produces the same session.
    """
    check_difficulty(base_difficulty)
    rng = make_rng(seed)
    skills = list(GENERATORS)
    questions: list[Question] = []

    for round_index in range(per_skill):
        level = base_difficulty - 1 + round_index
        level = max(MIN_DIFFICULTY, min(MAX_DIFFICULTY, level))

        round_skills = skills[:]
        rng.shuffle(round_skills)

        for skill in round_skills:
            question_seed = rng.randrange(10**9)
            questions.append(generate(skill, question_seed, level))

    return questions