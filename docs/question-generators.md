# Question generators

Each skill has its own generator in `generator/`. All generators:

- take a `seed` and a `difficulty` (1 to 5)
- are deterministic: the same seed and difficulty always give the same question
- return a `Question` with a `payload` (sent to the student) and an `answer` (kept on the server)
- have a `grade(question, user_answer)` function

## Skills

| Skill | Task | What difficulty changes |
|---|---|---|
| memory | Remember a digit sequence | Length 3 to 7 digits, shorter display time (3000 ms down to 1400 ms) |
| pattern | Find the next number | Rule: add, multiply, alternate, growing steps, Fibonacci-like |
| observation | Find the odd symbol in a grid | Grid 3x3 to 7x7, more similar-looking symbols from level 3 |
| stroop | Pick the ink color, not the word | 3 to 6 color options. Word and ink sometimes match at level 1, always conflict from level 2 |
| reaction | Tap when the signal appears | Stricter time limit (1000 ms down to 520 ms), decoy shapes from level 3 |
| shape_odd | Find the compound shape that differs in one property | Grid 3x3 to 5x5, subtler difference (color, then shape, fill, rotation) |
| shape_memory | Remember a sequence of compound shapes | Length 2 to 5, display time 4000 ms down to 2000 ms, decoys closer to the real shapes |
| shape_pattern | Find the next compound shape | Rule: color alternates, color cycles, rotation, then several rules together |

## Example

```python
from generator import generate, grade

q = generate("pattern", seed=7, difficulty=2)
print(q.payload)          # {'sequence': [...], 'choices': [...]}
print(grade(q, 16))       # True or False
```

## Security note

The `answer` is never sent to the client. For memory and stroop, the payload
must contain what the student sees (the digits, the ink color), but grading
always happens on the server.

## Compound shapes

A compound shape is plain data with five properties: `outer`, `inner`, `color`,
`fill` and `rotation`. The server only describes shapes; the client draws them
(for example as SVG). Rotation turns the inner shape, and is only used with
shapes where it is visible (triangle, star). Two shapes that look identical on
screen are treated as the same shape (`shape_key`).