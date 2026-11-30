# Scoring and sessions

## Session structure

A session has 15 questions: 3 rounds, and each round contains one question of
every skill in random order. Difficulty rises by one level each round
(levels 1, 2, 3 with the default `base_difficulty=2`). The same seed always
builds the same session, so the server can rebuild the questions when grading.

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