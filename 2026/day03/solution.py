"""Day 3: https://adventofcode.com/2026/day/3

Paste your input into input.txt, then: uv run aoc run 3
"""

from aoc.utils import lines

type GridT = list[list[int]]


def parse_input(data: str) -> GridT:
    rows = lines(data)
    grid = []
    for i in rows:
        line = [c for c in i]
        grid.append(line)

    return grid


def count_squares(grid: GridT, *, include_rotated: bool) -> int:
    grid_size = len(grid) - 1
    count = 0

    for square_size in range(1, grid_size):
        rotation_times = square_size if include_rotated else 1

        for i in range(grid_size - square_size + 1):
            for j in range(grid_size - square_size + 1):
                for rotation in range(rotation_times):
                    if (
                        grid[i][j + rotation] == "#"
                        and grid[i + rotation][j + square_size] == "#"
                        and grid[i + square_size - rotation][j] == "#"
                        and grid[i + square_size][j + square_size - rotation] == "#"
                    ):
                        count += 1

    return count


def part1(data: str) -> int | str:
    grid = parse_input(data)
    return count_squares(grid, include_rotated=False)


def part2(data: str) -> int | str:
    grid = parse_input(data)
    return count_squares(grid, include_rotated=True)
