"""Small helpers that come up in most AoC puzzles."""

from __future__ import annotations

import re
from collections.abc import Iterator

Point = tuple[int, int]  # (row, col)

DIRS4: list[Point] = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # N E S W
DIRS8: list[Point] = DIRS4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def lines(data: str) -> list[str]:
    """Non-empty-trailing lines of the input."""
    return data.strip("\n").splitlines()


def blocks(data: str) -> list[str]:
    """Input split on blank lines."""
    return data.strip("\n").split("\n\n")


def ints(text: str) -> list[int]:
    """Every integer (including negatives) in a string."""
    return [int(x) for x in re.findall(r"-?\d+", text)]


def grid(data: str) -> dict[Point, str]:
    """Parse a character grid into {(row, col): char}."""
    return {(r, c): ch for r, row in enumerate(lines(data)) for c, ch in enumerate(row)}


def neighbours(p: Point, diagonal: bool = False) -> Iterator[Point]:
    r, c = p
    for dr, dc in DIRS8 if diagonal else DIRS4:
        yield r + dr, c + dc
