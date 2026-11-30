import pytest
from generator import shape_pattern
from generator.shapes import shape_key

LEVELS = range(1, 6)


@pytest.mark.parametrize("level", LEVELS)
def test_exactly_one_correct_choice(level):
    for seed in range(100):
        q = shape_pattern.generate(seed, level)
        choices = q.payload["choices"]
        keys = [shape_key(s) for s in choices]
        assert len(choices) == 4
        assert len(set(keys)) == 4
        assert sum(shape_pattern.grade(q, i) for i in range(4)) == 1
        assert shape_pattern.grade(q, q.answer)


def test_level1_color_alternates():
    for seed in range(50):
        q = shape_pattern.generate(seed, 1)
        seq = q.payload["sequence"]
        colors = [s["color"] for s in seq]
        assert colors[0] != colors[1]
        assert colors[0] == colors[2] == colors[4]
        assert colors[1] == colors[3]
        assert q.payload["choices"][q.answer]["color"] == colors[1]


@pytest.mark.parametrize("level", (3, 4, 5))
def test_rotation_turns_90_each_step(level):
    for seed in range(50):
        q = shape_pattern.generate(seed, level)
        seq = q.payload["sequence"]
        for a, b in zip(seq, seq[1:]):
            assert (b["rotation"] - a["rotation"]) % 360 == 90
        correct = q.payload["choices"][q.answer]
        assert correct["rotation"] == (seq[-1]["rotation"] + 90) % 360


def test_five_shapes_shown():
    for level in LEVELS:
        assert len(shape_pattern.generate(1, level).payload["sequence"]) == 5


def test_same_seed_same_question():
    a = shape_pattern.generate(42, 4)
    b = shape_pattern.generate(42, 4)
    assert a.payload == b.payload
    assert a.answer == b.answer


def test_invalid_difficulty_rejected():
    for bad in (0, 6, -1):
        with pytest.raises(ValueError):
            shape_pattern.generate(1, bad)


def test_payload_has_only_sequence_and_choices():
    q = shape_pattern.generate(1, 3)
    assert set(q.payload) == {"sequence", "choices"}


def test_invisible_rotation_is_ignored_by_key():
    from generator.shapes import shape_key as key
    a = {"outer": "circle", "inner": "circle", "color": "red",
         "fill": "solid", "rotation": 0}
    assert key(a) == key(dict(a, rotation=90))
    b = dict(a, inner="triangle")
    assert key(b) != key(dict(b, rotation=90))