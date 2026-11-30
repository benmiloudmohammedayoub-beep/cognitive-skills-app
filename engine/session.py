"""Build a test session: a balanced, ordered list of questions."""
from generator import GENERATORS, generate
from generator.base import (
    Question,
    make_rng,
    check_difficulty,
    MIN_DIFFICULTY,
    MAX_DIFFICULTY,
)

ROUNDS = 3
QUESTIONS_PER_ROUND = 5


def _clamp(level: int) -> int:
    return max(MIN_DIFFICULTY, min(MAX_DIFFICULTY, level))


def build_session(
    seed: int,
    base_difficulty: int = 2,
    rounds: int = ROUNDS,
    levels: dict[str, int] | None = None,
    per_round: int = QUESTIONS_PER_ROUND,
    skills: list[str] | None = None,
) -> list[Question]:
    """Build a full test session of `rounds` * `per_round` questions.

    Each round picks `per_round` different skills. Skills used least so far
    are preferred, so over the session every skill appears about the same
    number of times. Difficulty rises by one level each round, starting one
    level below the skill's level.

    `levels` maps a skill to the student's level (1..5). Skills missing from
    `levels` use `base_difficulty`. `skills` limits which skills may be used
    (default: all of them).

    The same seed, levels and skills always produce the same session.
    """
    check_difficulty(base_difficulty)
    levels = levels or {}
    for skill, level in levels.items():
        if skill not in GENERATORS:
            raise ValueError(f"unknown skill: {skill}")
        check_difficulty(level)

    pool = list(skills) if skills is not None else list(GENERATORS)
    for skill in pool:
        if skill not in GENERATORS:
            raise ValueError(f"unknown skill: {skill}")
    if per_round > len(pool):
        raise ValueError("per_round cannot be larger than the number of skills")

    rng = make_rng(seed)
    usage = {skill: 0 for skill in pool}
    questions: list[Question] = []

    for round_index in range(rounds):
        order = pool[:]
        rng.shuffle(order)
        order.sort(key=lambda s: usage[s])      # stable: ties stay shuffled
        round_skills = order[:per_round]
        rng.shuffle(round_skills)

        for skill in round_skills:
            usage[skill] += 1
            skill_level = levels.get(skill, base_difficulty)
            difficulty = _clamp(skill_level - 1 + round_index)
            question_seed = rng.randrange(10**9)
            questions.append(generate(skill, question_seed, difficulty))

    return questions