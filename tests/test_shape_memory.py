import pytest
from generator import shape_memory
from generator.shapes import shape_key

LEVELS = range(1, 6)


@pytest.mark.parametrize("level", LEVELS)
def test_answer_points_to_shown_shapes_in_order(level):
    for seed in range(100):
        q = shape_memory.generate(seed, level)
        seq = q.payload["sequence"]
        choices = q.payload["choices"]
        assert len(q.answer) == len(seq)
        assert [choices[i] for i in q.answer] == seq
        assert shape_memory.grade(q, q.answer)


@pytest.mark.parametrize("level", LEVELS)
def test_all_choices_are_distinct(level):
    for seed in range(100):
        q = shape_memory.generate(seed, level)
        keys = [shape_key(s) for s in q.payload["choices"]]
        assert len(set(keys)) == len(keys)
        assert len(keys) == len(q.payload["sequence"]) + 3


def test_sequence_grows_and_time_shrinks():
    qs = [shape_memory.generate(1, level) for level in LEVELS]
    lengths = [len(q.payload["sequence"]) for q in qs]
    times = [q.payload["show_ms"] for q in qs]
    assert lengths == [2, 3, 3, 4, 5]
    assert times == sorted(times, reverse=True)


def test_same_seed_same_question():
    a = shape_memory.generate(42, 4)
    b = shape_memory.generate(42, 4)
    assert a.payload == b.payload
    assert a.answer == b.answer


def test_wrong_order_rejected():
    q = shape_memory.generate(1, 3)
    assert not shape_memory.grade(q, list(reversed(q.answer)))
    assert not shape_memory.grade(q, q.answer[:-1])
    assert not shape_memory.grade(q, None)
    assert not shape_memory.grade(q, "abc")


def test_invalid_difficulty_rejected():
    for bad in (0, 6, -1):
        with pytest.raises(ValueError):
            shape_memory.generate(1, bad)