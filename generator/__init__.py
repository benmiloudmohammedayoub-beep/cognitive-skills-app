"""Question generators for the cognitive skills."""
from . import (
    memory,
    pattern,
    observation,
    stroop,
    reaction,
    shape_odd,
    shape_memory,
    shape_pattern,
)
from .base import Question

GENERATORS = {
    "memory": memory,
    "pattern": pattern,
    "observation": observation,
    "stroop": stroop,
    "reaction": reaction,
    "shape_odd": shape_odd,
    "shape_memory": shape_memory,
    "shape_pattern": shape_pattern,
}


def generate(skill: str, seed: int, difficulty: int = 1) -> Question:
    """Generate a question for the given skill."""
    return GENERATORS[skill].generate(seed, difficulty)


def grade(question: Question, user_answer) -> bool:
    """Grade an answer using the right module for the question's skill."""
    return GENERATORS[question.skill].grade(question, user_answer)