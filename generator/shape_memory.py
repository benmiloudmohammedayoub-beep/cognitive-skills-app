"""Shape-memory question: remember a sequence of compound shapes."""
from .base import Question, make_rng, check_difficulty
from .shapes import random_shape, change_property, shape_key, PROPERTIES

SKILL = "shape_memory"

LENGTHS = {1: 2, 2: 3, 3: 3, 4: 4, 5: 5}
SHOW_MS = {1: 4000, 2: 3500, 3: 3000, 4: 2500, 5: 2000}
# How many properties a decoy shape differs by (fewer = harder to tell apart).
DECOY_CHANGES = {1: 4, 2: 3, 3: 2, 4: 1, 5: 1}
N_DECOYS = 3


def _make_decoy(rng, shape, changes):
    """Copy `shape` and change `changes` different properties."""
    decoy = dict(shape)
    for prop in rng.sample(list(PROPERTIES), changes):
        decoy = change_property(rng, decoy, prop)
    return decoy


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a sequence of compound shapes to remember.

    The payload holds the sequence (shown briefly) and the choices the
    student picks from. The answer is the list of choice indexes, in the
    order the shapes were shown.
    """
    check_difficulty(difficulty)
    rng = make_rng(seed)

    # Distinct shapes, so each choice has exactly one correct position.
    sequence, seen = [], set()
    while len(sequence) < LENGTHS[difficulty]:
        shape = random_shape(rng)
        if shape_key(shape) not in seen:
            seen.add(shape_key(shape))
            sequence.append(shape)

    # Decoys: look similar to a shown shape but are not in the sequence.
    choices = [dict(s) for s in sequence]
    while len(choices) < len(sequence) + N_DECOYS:
        source = rng.choice(sequence)
        decoy = _make_decoy(rng, source, DECOY_CHANGES[difficulty])
        if shape_key(decoy) not in seen:
            seen.add(shape_key(decoy))
            choices.append(decoy)

    rng.shuffle(choices)
    answer = [choices.index(s) for s in sequence]

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={
            "sequence": sequence,
            "show_ms": SHOW_MS[difficulty],
            "choices": choices,
        },
        answer=answer,
    )


def grade(question: Question, user_answer) -> bool:
    """Return True if the chosen indexes match the shown order exactly."""
    try:
        return [int(i) for i in user_answer] == question.answer
    except (TypeError, ValueError):
        return False