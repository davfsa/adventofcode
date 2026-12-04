"""Day 4: https://adventofcode.com/2026/day/4

Paste your input into input.txt, then: uv run aoc run 4
"""

from aoc.utils import lines


def calculate_cost(data: str) -> int:
    data = [c for c in data]
    data_len = len(data)
    for group_count in range(1, data_len + 1):
        if all(
            len({c for c in data[j::group_count]} - {"?"}) <= 1
            for j in range(group_count)
        ):
            return group_count

    return 0


def part1(data: str) -> int | str:
    rows = lines(data)
    return sum(calculate_cost(row) for row in rows)


def part2(data: str) -> int | str:
    return calculate_cost(data.replace("\n", ""))
