import pytest
from generator import GENERATORS, generate, grade

SKILLS = list(GENERATORS)
LEVELS = range(1, 6)


@pytest.mark.parametrize("skill", SKILLS)
@pytest.mark.parametrize("level", LEVELS)
def test_same_seed_same_question(skill, level):
    a = generate(skill, seed=42, difficulty=level)
    b = generate(skill, seed=42, difficulty=level)
    assert a.payload == b.payload
    assert a.answer == b.answer


@pytest.mark.parametrize("skill", SKILLS)
def test_different_seeds_vary(skill):
    payloads = [str(generate(skill, seed=s, difficulty=3).payload) for s in range(30)]
    assert len(set(payloads)) > 1


@pytest.mark.parametrize("skill", SKILLS)
def test_invalid_difficulty_rejected(skill):
    for bad in (0, 6, -1):
        with pytest.raises(ValueError):
            generate(skill, seed=1, difficulty=bad)


def test_memory_grading():
    q = generate("memory", seed=1, difficulty=2)
    assert grade(q, q.answer)
    assert not grade(q, [(q.answer[0] + 1) % 10] + q.answer[1:])
    assert not grade(q, "abc")


def test_memory_gets_longer_with_difficulty():
    easy = generate("memory", seed=5, difficulty=1)
    hard = generate("memory", seed=5, difficulty=5)
    assert len(hard.answer) > len(easy.answer)


@pytest.mark.parametrize("level", LEVELS)
def test_pattern_has_exactly_one_correct_choice(level):
    for seed in range(100):
        q = generate("pattern", seed=seed, difficulty=level)
        choices = q.payload["choices"]
        assert len(choices) == 4
        assert len(set(choices)) == 4
        assert choices.count(q.answer) == 1
        assert sum(grade(q, c) for c in choices) == 1


def test_observation_has_exactly_one_odd_cell():
    for level in LEVELS:
        for seed in range(50):
            q = generate("observation", seed=seed, difficulty=level)
            grid = q.payload["grid"]
            odd = grid[q.answer]
            assert grid.count(odd) == 1
            assert grade(q, q.answer)


def test_stroop_answer_is_ink_color():
    for seed in range(50):
        q = generate("stroop", seed=seed, difficulty=3)
        assert q.answer == q.payload["ink"]
        assert q.payload["word"] != q.payload["ink"]
        assert q.answer in q.payload["options"]
        assert grade(q, q.answer)


def test_reaction_grading():
    q = generate("reaction", seed=1, difficulty=1)
    assert grade(q, 400)
    assert not grade(q, 50)
    assert not grade(q, 5000)
    assert not grade(q, None)


def test_reaction_gets_stricter():
    easy = generate("reaction", seed=1, difficulty=1)
    hard = generate("reaction", seed=1, difficulty=5)
    assert hard.answer["max_good_ms"] < easy.answer["max_good_ms"]