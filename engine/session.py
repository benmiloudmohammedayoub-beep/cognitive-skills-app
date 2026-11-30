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


def _clamp(level: int) -> int:
    return max(MIN_DIFFICULTY, min(MAX_DIFFICULTY, level))


def build_session(
    seed: int,
    base_difficulty: int = 2,
    per_skill: int = QUESTIONS_PER_SKILL,
    levels: dict[str, int] | None = None,
) -> list[Question]:
    """Build a full test session.

    The session has `per_skill` rounds. Each round contains one question
    of every skill, in random order. Within a skill, difficulty rises by
    one level each round, starting one level below that skill's level.

    `levels` maps a skill name to the student's level (1..5) for that skill.
    Skills missing from `levels` use `base_difficulty`.

    The same seed and levels always produce the same session.
    """
    check_difficulty(base_difficulty)
    levels = levels or {}
    for skill, level in levels.items():
        if skill not in GENERATORS:
            raise ValueError(f"unknown skill: {skill}")
        check_difficulty(level)

    rng = make_rng(seed)
    skills = list(GENERATORS)
    questions: list[Question] = []

    for round_index in range(per_skill):
        round_skills = skills[:]
        rng.shuffle(round_skills)

        for skill in round_skills:
            skill_level = levels.get(skill, base_difficulty)
            difficulty = _clamp(skill_level - 1 + round_index)
            question_seed = rng.randrange(10**9)
            questions.append(generate(skill, question_seed, difficulty))

    return questions