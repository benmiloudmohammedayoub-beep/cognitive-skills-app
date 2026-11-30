# Scoring and sessions

## Session structure

A session has 15 questions: 3 rounds of 5 questions. Each round uses 5 different
skills out of the 8 available, and skills used least so far are preferred. So in
every session, 7 skills appear twice and 1 skill appears once. Difficulty rises
by one level each round (levels 1, 2, 3 with the default `base_difficulty=2`).
The same seed always builds the same session, so the server can rebuild the
questions when grading.

## Points per question (0 to 100)

| Case | Points |
|---|---|
| Wrong answer or no answer | 0 |
| Correct answer | 70 |
| Speed bonus | up to 30, decreasing linearly with response time |

- Reference time for normal questions: 20 seconds (5 minutes / 15 questions).
  A correct answer slower than that keeps the 70 base points.
- Reference time for reaction questions: the `max_good_ms` of the question.
- Reaction answers under 100 ms are rejected as anticipation.

## Aggregates

- **Total score:** average of all question points (0 to 100).
- **Skill score:** average of the question points of that skill.
- **Accuracy:** percentage of correct answers.
- **Mistakes:** the wrong answers, each with the correct answer attached.

## Terminal version

`python play.py` runs a full session in the terminal. Reaction results there are
not meaningful because they measure Enter key presses, not screen taps. The
reaction limits will be calibrated on phones in the student interface phase.

## Adaptive levels (per skill)

Each student has a level from 1 to 5 for every skill, starting at 2.
`build_session(seed, levels={...})` generates each question at the level of its skill.
Inside a session the difficulty still rises by one each round, starting one level
below the student's level (level 4 gives 3, 4, 5).

After a session, `update_levels` changes each skill's level using that skill's score:

| Skill score | Change |
|---|---|
| 75 or more | level + 1 (max 5) |
| below 40 | level - 1 (min 1) |
| between | unchanged |

- Skills are independent: a strong memory raises only the memory level.
- `reaction` is frozen until it is calibrated on phones.
- The rule is simple on purpose, so teachers can understand it. A machine-learning
  model can replace it later, once real data exists.