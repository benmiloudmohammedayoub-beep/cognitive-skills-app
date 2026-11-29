"""Question generators for the five cognitive skills."""
from . import memory, pattern, observation, stroop, reaction
from .base import Question

GENERATORS = {
    "memory": memory,
    "pattern": pattern,
    "observation": observation,
    "stroop": stroop,
    "reaction": reaction,
}


def generate(skill: str, seed: int, difficulty: int = 1) -> Question:
    """Generate a question for the given skill."""
    return GENERATORS[skill].generate(seed, difficulty)


def grade(question: Question, user_answer) -> bool:
    """Grade an answer using the right module for the question's skill."""
    return GENERATORS[question.skill].grade(question, user_answer)