"""Day 9: https://adventofcode.com/2026/day/9

Paste your input into input.txt, then: uv run aoc run 9
"""

# Personal note:
#
# This day was absolutely pain and got me stuck for multiple days, to the point that I had to refer
# to partial answers to solve it, and it still took me a long long while.
# The code isnt the nicest nor the fastest, but it works :)
# I might come back to rewrite this or to improve it in the future

import itertools
import typing

from aoc.utils import lines

type Matrix = list[list[str]]
type Directions = typing.Literal["up", "down", "left", "right"]

OBSTRUCTION = "#"
DAMAGED_TRACE = "."

TRACE_VERTICAL = "|"
TRACE_HORIZONTAL = "-"
TRACE_BR = "F"
TRACE_BL = "7"
TRACE_AR = "L"
TRACE_AL = "J"

COST = {
    TRACE_VERTICAL: 2,
    TRACE_HORIZONTAL: 3,
    TRACE_BR: 5,
    TRACE_BL: 7,
    TRACE_AR: 11,
    TRACE_AL: 13,
}

TOP_CONNECTION = {TRACE_VERTICAL, TRACE_AR, TRACE_AL}
BOTTOM_CONNECTION = {TRACE_VERTICAL, TRACE_BR, TRACE_BL}
RIGHT_CONNECTION = {TRACE_HORIZONTAL, TRACE_AR, TRACE_BR}
LEFT_CONNECTION = {TRACE_HORIZONTAL, TRACE_BL, TRACE_AL}

TOP_POSSIBLE = TOP_CONNECTION | {DAMAGED_TRACE}
BOTTOM_POSSIBLE = BOTTOM_CONNECTION | {DAMAGED_TRACE}
RIGHT_POSSIBLE = RIGHT_CONNECTION | {DAMAGED_TRACE}
LEFT_POSSIBLE = LEFT_CONNECTION | {DAMAGED_TRACE}

SHAPE_FOR: dict[frozenset[Directions], str] = {
    frozenset({"up", "down"}): TRACE_VERTICAL,
    frozenset({"left", "right"}): TRACE_HORIZONTAL,
    frozenset({"down", "right"}): TRACE_BR,
    frozenset({"down", "left"}): TRACE_BL,
    frozenset({"up", "right"}): TRACE_AR,
    frozenset({"up", "left"}): TRACE_AL,
}
DIRS_OF: dict[str, frozenset[Directions]] = {
    shape: dirs for dirs, shape in SHAPE_FOR.items()
}

STEP: dict[Directions, tuple[int, int]] = {
    "up": (0, -1),
    "down": (0, 1),
    "left": (-1, 0),
    "right": (1, 0),
}


def walk_chain(
    matrix: Matrix, x: int, y: int, came_from: tuple[int, int]
) -> tuple[int, int]:
    prev = came_from
    while True:
        shape = matrix[y][x]

        for d in DIRS_OF[shape]:
            dx, dy = STEP[d]

            next = (x + dx, y + dy)
            if next != prev:
                break

        new_x, new_y = next
        if next == came_from or matrix[new_y][new_x] == DAMAGED_TRACE:
            return x, y

        prev, x, y = (x, y), new_x, new_y


def closes_small_loop(matrix: Matrix, x: int, y: int, dirs: frozenset[str]) -> bool:
    ends = []
    for d in dirs:
        dx, dy = STEP[d]

        new_x = x + dx
        new_y = y + dy
        if matrix[new_y][new_x] == DAMAGED_TRACE:
            return False  # one side is still open, so no loop gets closed

        ends.append((new_x, new_y))

    a, b = ends
    if walk_chain(matrix, *a, came_from=(x, y)) != b:
        return False  # the two neighbours are on different chains

    # Can only close loop if its the last one
    remaining = sum(row.count(DAMAGED_TRACE) for row in matrix)
    return remaining > 1


def parse_input(data: str) -> Matrix:
    rows = lines(data)

    matrix: Matrix = []
    for row in rows:
        matrix.append([c for c in row])

    return matrix


def neighbours(matrix: Matrix, x: int, y: int) -> tuple[str, str, str, str]:
    size_x, size_y = len(matrix[0]), len(matrix)

    top = matrix[y - 1][x] if y > 0 else OBSTRUCTION
    bottom = matrix[y + 1][x] if y + 1 < size_y else OBSTRUCTION
    left = matrix[y][x - 1] if x > 0 else OBSTRUCTION
    right = matrix[y][x + 1] if x + 1 < size_x else OBSTRUCTION

    return top, bottom, left, right


def options(matrix: Matrix, x: int, y: int) -> tuple[set[Directions], set[Directions]]:
    top, bottom, left, right = neighbours(matrix, x, y)

    definite = set()
    possible = set()

    if top in BOTTOM_CONNECTION:
        definite.add("up")
    if bottom in TOP_CONNECTION:
        definite.add("down")
    if left in RIGHT_CONNECTION:
        definite.add("left")
    if right in LEFT_CONNECTION:
        definite.add("right")

    if top in BOTTOM_POSSIBLE:
        possible.add("up")
    if bottom in TOP_POSSIBLE:
        possible.add("down")
    if left in RIGHT_POSSIBLE:
        possible.add("left")
    if right in LEFT_POSSIBLE:
        possible.add("right")

    return definite, possible


def guesses_for(matrix: Matrix, x: int, y: int) -> list[frozenset[Directions]]:
    definite, possible = options(matrix, x, y)

    if len(definite) == 0:
        tries = [frozenset(i) for i in itertools.combinations(possible, r=2)]
    else:
        tries = [frozenset(definite | {i}) for i in possible if i not in definite]

    return tries


def most_possible_cell(matrix: Matrix) -> tuple[int, int, list[frozenset[Directions]]]:
    best: tuple[int, int, list[frozenset[Directions]]] | None = None

    for y, row in enumerate(matrix):
        for x, t in enumerate(row):
            if t != DAMAGED_TRACE:
                continue

            guesses = guesses_for(matrix, x, y)
            if best is None or len(guesses) < len(best[2]):
                best = (x, y, guesses)
                if len(guesses) == 2:
                    assert best
                    return best

    assert best
    return best


def resolve(matrix: Matrix, x: int, y: int) -> str | None:
    definite, possible = options(matrix, x, y)

    dirs: frozenset[Directions] | None = None
    if len(definite) == 2:
        dirs = frozenset(definite)

    elif len(definite) > 2:
        raise RuntimeError("wrong board")

    elif len(possible) == 2:
        dirs = frozenset(possible)

    elif len(possible) < 2:
        raise RuntimeError("wrong board")

    to_place = None
    if dirs:
        if closes_small_loop(matrix, x, y, dirs):
            raise RuntimeError("small loop")

        to_place = SHAPE_FOR[dirs]
        matrix[y][x] = to_place

    return to_place


def populate_known(matrix: Matrix) -> int:
    size_x, size_y = len(matrix[0]), len(matrix)

    while True:
        changed = False
        todo = 0

        for x in range(size_x):
            for y in range(size_y):
                t = matrix[y][x]
                if t != DAMAGED_TRACE:
                    continue

                todo += 1

                placed = resolve(matrix, x, y)
                if placed:
                    changed = True

        if not changed:
            break

    return todo


def solve(matrix: Matrix) -> Matrix | None:
    matrix_copy = [m.copy() for m in matrix]

    try:
        todo = populate_known(matrix_copy)
    except RuntimeError:
        return None

    if todo == 0:
        return matrix_copy

    x, y, guesses = most_possible_cell(matrix_copy)
    for dirs in guesses:
        if closes_small_loop(matrix_copy, x, y, dirs):
            continue

        attempt = [row.copy() for row in matrix_copy]
        attempt[y][x] = SHAPE_FOR[dirs]

        solved = solve(attempt)
        if solved:
            return solved

    return None


def print_matrix(matrix: Matrix):
    for r in matrix:
        for c in r:
            print(c, end="")

        print()


def calculate_cost(matrix: Matrix) -> int:
    cost = 0
    for y, r in enumerate(matrix):
        for x, c in enumerate(r):
            if c not in COST:
                continue

            cost += COST[c] * (1 + y + x * 1000)

    return cost


def part1(data: str) -> int | str:
    matrix = parse_input(data)

    populate_known(matrix)

    return calculate_cost(matrix)


def part2(data: str) -> int | str:
    matrix = parse_input(data)

    matrix = solve(matrix)
    assert matrix

    return calculate_cost(matrix)
