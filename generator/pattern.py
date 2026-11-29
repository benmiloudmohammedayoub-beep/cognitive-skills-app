"""Pattern question: find the next number in a sequence."""
from .base import Question, make_rng, check_difficulty

SKILL = "pattern"


def _build_sequence(rng, difficulty):
    """Return (shown_sequence, next_value) based on difficulty."""
    start = rng.randint(1, 9)

    if difficulty == 1:                          # add a constant: 3, 6, 9, ...
        step = rng.randint(2, 5)
        seq = [start + step * i for i in range(5)]
    elif difficulty == 2:                        # multiply: 2, 4, 8, ...
        ratio = rng.randint(2, 3)
        seq = [start * ratio ** i for i in range(5)]
    elif difficulty == 3:                        # alternating add/subtract
        a, b = rng.randint(3, 8), rng.randint(1, 2)
        seq = [start]
        for i in range(5):
            seq.append(seq[-1] + (a if i % 2 == 0 else -b))
    elif difficulty == 4:                        # growing steps: +1, +2, +3, ...
        seq = [start]
        for i in range(1, 6):
            seq.append(seq[-1] + i)
    else:                                        # Fibonacci-like
        a, b = rng.randint(1, 4), rng.randint(1, 4)
        seq = [a, b]
        for _ in range(4):
            seq.append(seq[-1] + seq[-2])

    return seq[:-1], seq[-1]


def generate(seed: int, difficulty: int = 1) -> Question:
    """Generate a 'what comes next?' question with 4 choices."""
    check_difficulty(difficulty)
    rng = make_rng(seed)

    shown, correct = _build_sequence(rng, difficulty)

    wrong = set()
    while len(wrong) < 3:
        candidate = correct + rng.choice([-1, 1]) * rng.randint(1, 6)
        if candidate != correct and candidate > 0:
            wrong.add(candidate)

    choices = sorted(wrong) + [correct]
    rng.shuffle(choices)

    return Question(
        skill=SKILL,
        difficulty=difficulty,
        seed=seed,
        payload={"sequence": shown, "choices": choices},
        answer=correct,
    )


def grade(question: Question, user_answer) -> bool:
    """Return True if the chosen number is the correct one."""
    try:
        return int(user_answer) == question.answer
    except (TypeError, ValueError):
        return False