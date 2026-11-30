"""Compound shapes: a shape inside another shape, described as plain data.

The server only describes shapes. The phone draws them (for example as SVG).
A shape is a dict like:
    {"outer": "circle", "inner": "triangle", "color": "red",
     "fill": "solid", "rotation": 90}
"""
import random

OUTERS = ["circle", "square", "triangle", "hexagon"]
INNERS = ["circle", "square", "triangle", "star"]
COLORS = ["red", "blue", "green", "yellow", "purple"]
FILLS = ["solid", "outline"]
ROTATIONS = [0, 90, 180, 270]
# Rotation turns the INNER shape. A circle or a square looks the same after
# a rotation, so questions where rotation is the difference use only these.
ROTATABLE_INNERS = ["triangle", "star"]

PROPERTIES = {
    "outer": OUTERS,
    "inner": INNERS,
    "color": COLORS,
    "fill": FILLS,
    "rotation": ROTATIONS,
}

Shape = dict


def random_shape(rng: random.Random) -> Shape:
    """Return a random compound shape."""
    return {name: rng.choice(values) for name, values in PROPERTIES.items()}


def change_property(rng: random.Random, shape: Shape, prop: str) -> Shape:
    """Return a copy of `shape` with exactly one property changed."""
    options = [v for v in PROPERTIES[prop] if v != shape[prop]]
    new = dict(shape)
    new[prop] = rng.choice(options)
    return new


def shape_key(shape: Shape) -> tuple:
    """A hashable identity of how a shape LOOKS, to detect duplicates.

    Rotation is ignored when the inner shape looks the same after turning
    (circle, square), so two such shapes count as identical.
    """
    rotation = shape["rotation"] if shape["inner"] in ROTATABLE_INNERS else 0
    return tuple(
        rotation if name == "rotation" else shape[name] for name in PROPERTIES
    )


