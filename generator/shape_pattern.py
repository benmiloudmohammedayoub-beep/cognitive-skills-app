"""Shape-pattern question: find the next compound shape in a sequence."""
from .base import Question, make_rng, check_difficulty
from .shapes import (
    random_shape,
    change_property,
    shape_key,
    PROPERTIES,
    ROTATABLE_INNERS,
)

SKILL = "shape_pattern"
SHOWN = 5

# Rules by level: (property, cycle length). Each property follows its own cycle.
RULES = {
    1: [("color", 2)],
    2: [("color", 3)],
    3: [("rotation", 4)],
    4: [("color", 2), ("rotation", 4)],
    5: [("outer", 3), ("color", 2), ("rotation", 4)],
}


def _cycle(rng, prop, length):
    """Return the values a property cycles through."""
    values = PROPERTIES[prop]
    if prop == "rotation":
        start = rng.randrange(len(values))
        return values[start:] + values[:start]      # always turns +90 degrees
    return rng.sample(values, length)


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a sequence of 5 shapes; the answer is the index of the 6th."""
    check_difficulty(difficulty)
    rng = make_rng(seed)
    rules = RULES[difficulty]

    base = random_shape(rng)
    if any(prop == "rotation" for prop, _ in rules):
        base["inner"] = rng.choice(ROTATABLE_INNERS)   # so the turn is visible

    cycles = {prop: _cycle(rng, prop, n) for prop, n in rules}

    def shape_at(i):
        shape = dict(base)
        for prop, cycle in cycles.items():
            shape[prop] = cycle[i % len(cycle)]
        return shape

    sequence = [shape_at(i) for i in range(SHOWN)]
    correct = shape_at(SHOWN)

    # Decoys: the correct shape with one visible property changed.
    props = [
        p for p in PROPERTIES
        if p != "rotation" or correct["inner"] in ROTATABLE_INNERS
    ]
    choices = [correct]
    seen = {shape_key(correct)}
    while len(choices) < 4:
        decoy = change_property(rng, correct, rng.choice(props))
        if shape_key(decoy) not in seen:
            seen.add(shape_key(decoy))
            choices.append(decoy)

    rng.shuffle(choices)

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={"sequence": sequence, "choices": choices},
        answer=choices.index(correct),
    )


def grade(question: Question, user_answer) -> bool:
    """Return True if the chosen choice index is the correct next shape."""
    try:
        return int(user_answer) == question.answer
    except (TypeError, ValueError):
        return False