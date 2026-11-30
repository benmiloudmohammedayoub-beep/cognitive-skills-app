"""Terminal version of the test: play a full session and see your results."""
import os
import random
import time

from engine.scoring import Submission, score_session
from engine.session import build_session

ANSI = {
    "red": "31", "green": "32", "yellow": "33",
    "blue": "34", "purple": "35", "orange": "38;5;208",
}


def colored(text: str, color: str) -> str:
    return f"\033[{ANSI[color]}m{text}\033[0m"


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def ask_memory(q):
    clear()
    print("Memorize this sequence:\n")
    print("   " + "  ".join(str(d) for d in q.payload["sequence"]))
    time.sleep(q.payload["show_ms"] / 1000)
    clear()
    start = time.perf_counter()
    text = input("Type the digits (no spaces): ").strip()
    ms = (time.perf_counter() - start) * 1000
    return Submission([c for c in text if c.isdigit()] or None, ms)


def ask_pattern(q):
    print("What comes next?\n")
    print("   " + ", ".join(str(n) for n in q.payload["sequence"]) + ", ?\n")
    print("Choices:", "   ".join(str(c) for c in q.payload["choices"]))
    start = time.perf_counter()
    text = input("\nYour answer: ").strip()
    ms = (time.perf_counter() - start) * 1000
    return Submission(text or None, ms)


def ask_observation(q):
    size = q.payload["size"]
    grid = q.payload["grid"]
    print("Find the different symbol. Type its cell number (starting at 0).\n")
    for row in range(size):
        cells = grid[row * size:(row + 1) * size]
        print("   " + " ".join(f"{c:>2}" for c in cells))
    start = time.perf_counter()
    text = input(f"\nCell number (0-{size * size - 1}): ").strip()
    ms = (time.perf_counter() - start) * 1000
    return Submission(text or None, ms)


def ask_stroop(q):
    print("Type the INK color, not the word.\n")
    print("   " + colored(q.payload["word"].upper(), q.payload["ink"]) + "\n")
    print("Options:", ", ".join(q.payload["options"]))
    start = time.perf_counter()
    text = input("\nInk color: ").strip().lower()
    ms = (time.perf_counter() - start) * 1000
    return Submission(text or None, ms)


def ask_reaction(q):
    print("Reaction test: wait for GO, then press Enter as fast as you can.")
    input("Press Enter to start...")
    time.sleep(q.payload["delay_ms"] / 1000)
    print("\n   >>> GO <<<")
    start = time.perf_counter()
    input()
    ms = (time.perf_counter() - start) * 1000
    return Submission(ms, ms)


ASKERS = {
    "memory": ask_memory,
    "pattern": ask_pattern,
    "observation": ask_observation,
    "stroop": ask_stroop,
    "reaction": ask_reaction,
}


def main() -> None:
    seed = random.randint(0, 10**9)
    session = build_session(seed, skills=list(ASKERS))
    submissions = []

    clear()
    print(f"Cognitive skills test: {len(session)} questions (seed {seed})")
    input("Press Enter to begin...")

    for number, q in enumerate(session, start=1):
        clear()
        print(f"Question {number}/{len(session)}  [{q.skill}, level {q.difficulty}]\n")
        submissions.append(ASKERS[q.skill](q))

    result = score_session(session, submissions)

    clear()
    print("=== RESULTS ===\n")
    print(f"Total score : {result.total_score} / 100")
    print(f"Accuracy    : {result.accuracy}%\n")
    print("Per skill:")
    for skill, score in sorted(result.skill_scores.items()):
        print(f"   {skill:<12} {score}")

    print(f"\nMistakes ({len(result.mistakes)}):")
    for m in result.mistakes:
        print(f"   [{m.skill}] you: {m.user_answer}  |  correct: {m.correct_answer}")


if __name__ == "__main__":
    main()