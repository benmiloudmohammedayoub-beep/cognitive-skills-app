import pytest
from generator import shape_odd
from generator.shapes import PROPERTIES, ROTATABLE_INNERS

LEVELS = range(1, 6)


def differing_props(a, b):
    return [p for p in PROPERTIES if a[p] != b[p]]


@pytest.mark.parametrize("level", LEVELS)
def test_one_odd_shape_differing_in_one_property(level):
    for seed in range(100):
        q = shape_odd.generate(seed, level)
        grid = q.payload["grid"]
        odd = grid[q.answer]
        others = [s for i, s in enumerate(grid) if i != q.answer]
        assert len(grid) == q.payload["size"] ** 2
        assert all(s == others[0] for s in others)
        assert len(differing_props(odd, others[0])) == 1
        assert shape_odd.grade(q, q.answer)


def test_same_seed_same_question():
    a = shape_odd.generate(42, 3)
    b = shape_odd.generate(42, 3)
    assert a.payload == b.payload
    assert a.answer == b.answer


def test_grid_grows_with_difficulty():
    sizes = [shape_odd.generate(1, level).payload["size"] for level in LEVELS]
    assert sizes == [3, 3, 4, 4, 5]


def test_rotation_differences_are_visible():
    for level in (4, 5):
        for seed in range(200):
            q = shape_odd.generate(seed, level)
            grid = q.payload["grid"]
            odd = grid[q.answer]
            other = grid[(q.answer + 1) % len(grid)]
            if odd["rotation"] != other["rotation"]:
                assert odd["inner"] in ROTATABLE_INNERS


def test_invalid_difficulty_rejected():
    for bad in (0, 6, -1):
        with pytest.raises(ValueError):
            shape_odd.generate(1, bad)


def test_wrong_answer_rejected():
    q = shape_odd.generate(1, 2)
    wrong = (q.answer + 1) % len(q.payload["grid"])
    assert not shape_odd.grade(q, wrong)
    assert not shape_odd.grade(q, None)


def test_payload_does_not_leak_answer():
    q = shape_odd.generate(1, 3)
    assert set(q.payload) == {"grid", "size"}