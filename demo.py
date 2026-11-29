"""Quick demo: print one random question per skill and grade a correct answer."""
import random
from generator import GENERATORS, generate, grade

for skill in GENERATORS:
    seed = random.randint(0, 10**6)
    q = generate(skill, seed, difficulty=3)
    print(f"--- {skill} (seed={seed}) ---")
    print("Shown to student:", q.payload)
    print("Correct answer  :", q.answer)
    sample = 300 if skill == "reaction" else q.answer
    print("Graded correct? :", grade(q, sample))
    print()