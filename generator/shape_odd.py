"""Shape-odd question: find the compound shape that differs in one property."""
from .base import Question, make_rng, check_difficulty
from .shapes import random_shape, change_property, ROTATABLE_INNERS

SKILL = "shape_odd"

# Which property can be the difference, by level. Higher levels are subtler.
ODD_PROPERTIES = {
    1: ["color", "outer"],
    2: ["color", "outer", "inner"],
    3: ["inner", "fill"],
    4: ["fill", "rotation"],
    5: ["rotation"],
}


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a grid of compound shapes where exactly one shape is different.

    All shapes are identical except one, which differs in a single property.
    Difficulty controls the grid size (3x3 to 5x5) and how subtle the
    difference is. The answer is the index of the odd shape.
    """
    check_difficulty(difficulty)
    rng = make_rng(seed)

    size = 2 + (difficulty + 1) // 2                 # 3, 3, 4, 4, 5
    prop = rng.choice(ODD_PROPERTIES[difficulty])

    base = random_shape(rng)
    if prop == "rotation":
        base["inner"] = rng.choice(ROTATABLE_INNERS)  # so the turn is visible
    odd = change_property(rng, base, prop)

    total = size * size
    odd_index = rng.randrange(total)
    grid = [dict(odd) if i == odd_index else dict(base) for i in range(total)]

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={"grid": grid, "size": size},
        answer=odd_index,
    )


def grade(question: Question, user_answer) -> bool:
    """Return True if the tapped cell index is the odd shape."""
    try:
        return int(user_answer) == question.answer
    except (TypeError, ValueError):
        return False