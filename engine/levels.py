"""Per-skill adaptive levels: update a student's levels after a session."""
from generator import GENERATORS
from generator.base import MIN_DIFFICULTY, MAX_DIFFICULTY

from .scoring import SessionResult

START_LEVEL = 2
RAISE_AT = 75.0      # skill score at or above this raises the level
LOWER_BELOW = 40.0   # skill score below this lowers the level
FROZEN_SKILLS = {"reaction"}   # not calibrated yet, so its level never changes


def initial_levels() -> dict[str, int]:
    """Starting levels for a new student."""
    return {skill: START_LEVEL for skill in GENERATORS}


def update_levels(levels: dict[str, int], result: SessionResult) -> dict[str, int]:
    """Return new levels based on the per-skill scores of a finished session.

    The input dict is not modified.
    """
    new = dict(levels)
    for skill, score in result.skill_scores.items():
        if skill in FROZEN_SKILLS or skill not in new:
            continue
        if score >= RAISE_AT:
            new[skill] = min(MAX_DIFFICULTY, new[skill] + 1)
        elif score < LOWER_BELOW:
            new[skill] = max(MIN_DIFFICULTY, new[skill] - 1)
    return new