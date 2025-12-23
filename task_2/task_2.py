from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from typing import Iterable, List, Tuple


@dataclass
class Segment:
    start: Tuple[float, float]
    end: Tuple[float, float]


def generate_segments(
    level: int,
    length: float,
    origin: Tuple[float, float] = (0.0, -200.0),
    angle_degrees: float = 90.0,
) -> List[Segment]:
    if level <= 0 or length <= 0:
        return []
    x, y = origin
    radians = math.radians(angle_degrees)
    x2 = x + length * math.cos(radians)
    y2 = y + length * math.sin(radians)
    segment = Segment((x, y), (x2, y2))
    next_length = length * math.sqrt(2) / 2
    left = generate_segments(level - 1, next_length, (x2, y2), angle_degrees + 45)
    right = generate_segments(level - 1, next_length, (x2, y2), angle_degrees - 45)
    return [segment] + left + right


def draw_tree(segments: Iterable[Segment]) -> None:
    import turtle

    turtle.tracer(0, 0)
    turtle.speed("fastest")
    turtle.hideturtle()
    for segment in segments:
        turtle.penup()
        turtle.goto(segment.start)
        turtle.pendown()
        turtle.goto(segment.end)
    turtle.update()
    turtle.done()


def ask_level(default: int = 6, arg: str | None = None) -> int:
    text = arg if arg is not None else ""
    if not text:
        try:
            text = input(f"Enter recursion level (default {default}): ").strip()
        except EOFError:
            text = ""
    if not text:
        return default
    try:
        return max(0, int(text))
    except ValueError:
        return default


if __name__ == "__main__":
    cli_arg = sys.argv[1] if len(sys.argv) > 1 else None
    recursion_level = ask_level(arg=cli_arg)
    tree_segments = generate_segments(level=recursion_level, length=120.0)
    print(f"Generated {len(tree_segments)} segments for level {recursion_level}")
    draw_tree(tree_segments)
