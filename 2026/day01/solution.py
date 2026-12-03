"""Day 1: https://adventofcode.com/2026/day/1

Paste your input into input.txt, then: uv run aoc run 1
"""

from aoc.utils import ints, lines


def get_3_mult(rows: list[str], *, reversed: bool) -> int:
    results: dict[int, int] = {}

    for r in rows:
        n = int(r)
        results[n] = results.get(n, 0) + 1

    sorted_items = sorted(results.items(), key=lambda i: i[1], reverse=reversed)

    return sorted_items[0][0] * sorted_items[1][0] * sorted_items[2][0]


def part1(data: str) -> int | str:
    rows = lines(data)
    return get_3_mult(rows, reversed=True)


def part2(data: str) -> int | str:
    rows = lines(data)
    return get_3_mult(rows, reversed=False)
