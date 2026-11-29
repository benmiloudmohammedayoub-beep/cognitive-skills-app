"""Shared types for all question generators."""
from dataclasses import dataclass, field
from typing import Any
import random

MIN_DIFFICULTY = 1
MAX_DIFFICULTY = 5


@dataclass
class Question:
    """A single generated question.

    Attributes:
        skill: Skill name (memory, pattern, observation, stroop, reaction).
        difficulty: Level from 1 (easy) to 5 (hard).
        seed: The seed that generated this question (same seed = same question).
        payload: Data the client needs to display the question.
        answer: The correct answer. Stays on the server.
    """
    skill: str
    difficulty: int
    seed: int
    payload: dict[str, Any]
    answer: Any = field(repr=False)


def make_rng(seed: int) -> random.Random:
    """Return an isolated random generator, so results are reproducible."""
    return random.Random(seed)


def check_difficulty(difficulty: int) -> None:
    """Raise ValueError if difficulty is outside 1..5."""
    if not MIN_DIFFICULTY <= difficulty <= MAX_DIFFICULTY:
        raise ValueError(
            f"difficulty must be between {MIN_DIFFICULTY} and {MAX_DIFFICULTY}"
        )