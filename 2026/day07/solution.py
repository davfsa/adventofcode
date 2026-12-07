"""Day 7: https://adventofcode.com/2026/day/7

Paste your input into input.txt, then: uv run aoc run 7
"""

import fractions
import re

from aoc.utils import lines

WANTED_ITEM_PART_1 = "SHOVEL"
WANTED_ITEM_PART_2 = "X"


_INSTRUCTION_REGEX = re.compile(r"^(\w+) (is at|is between|is) (.+)$")
_EXACT_COORDINATE_REGEX = re.compile(r"^(\d+),(\d+)$")
_OFFSET_COORDINATE_REGEX = re.compile(r"^([+-]?\d+),([+-]?\d+) from (\w+)$")
_MID_POINT_REGEX = re.compile(r"^(\w+) and (\w+)$")

type MatrixRowT = list[int | fractions.Fraction]
type MatrixT = list[MatrixRowT]


def parse_coordinates(
    data: str,
) -> tuple[list[tuple[dict[str, int], tuple[int, int]]], list[str]]:
    rows = lines(data)

    # [(coeffs, (x,y))]
    parsed: list[tuple[dict[str, int], tuple[int, int]]] = []
    coeffs = set()

    for row in rows:
        match = _INSTRUCTION_REGEX.search(row)
        if not match:
            raise RuntimeError(f"Unable to parse instruction: {row}")

        obj, variant, raw_coords = match.groups()

        instruction: tuple[dict[str, int], tuple[int, int]]
        match variant:
            case "is at":
                match = _EXACT_COORDINATE_REGEX.search(raw_coords)
                if not match:
                    raise RuntimeError(f"Unable to parse coords: {raw_coords}")

                x, y = match.groups()

                # A = [x, y]
                instruction = ({obj: 1}, (int(x), int(y)))

            case "is between":
                match = _MID_POINT_REGEX.search(raw_coords)
                if not match:
                    raise RuntimeError(f"Unable to parse coords: {raw_coords}")

                item_a, item_b = match.groups()

                # A = (B + C) / 2 -> 2A - B - C = 0
                instruction = ({obj: 2, item_a: -1, item_b: -1}, (0, 0))
                coeffs.add(item_a)
                coeffs.add(item_b)

            case "is":
                match = _OFFSET_COORDINATE_REGEX.search(raw_coords)
                if not match:
                    raise RuntimeError(f"Unable to parse coords: {raw_coords}")

                x_offset, y_offset, item = match.groups()

                # A = [x, y] + B -> A - B = [x, y]
                instruction = ({obj: 1, item: -1}, (int(x_offset), int(y_offset)))
                coeffs.add(item)

            case _:
                raise RuntimeError(f"Invalid position variant: {row}")

        parsed.append(instruction)
        coeffs.add(obj)

    return parsed, list(coeffs)


def eliminate(matrix: MatrixT, coeff_count: int) -> None:
    pivot_row_n = 0

    for col in range(coeff_count):
        # Step 1: Find the row to pivot on
        pivot_row: MatrixRowT | None = None
        for row_n in range(pivot_row_n, len(matrix)):
            if matrix[row_n][col] == 0:
                continue

            matrix[pivot_row_n], matrix[row_n] = matrix[row_n], matrix[pivot_row_n]
            pivot_row = matrix[pivot_row_n]
            break

        if pivot_row is None:
            continue

        # Step 2: Normalize the pivot row
        p = pivot_row[col]
        for i in range(len(pivot_row)):
            if pivot_row[i] == 0:
                continue

            pivot_row[i] = fractions.Fraction(pivot_row[i]) / p

        # Step 3: Eliminate the column in all the other rows
        for row in matrix:
            if row is pivot_row:
                continue

            factor = row[col]
            if factor != 0:
                for i in range(len(row)):
                    if pivot_row[i] == 0:
                        continue

                    row[i] = row[i] - factor * pivot_row[i]

        pivot_row_n += 1


def build_matrix(
    coeffs: list[str], equations: list[tuple[dict[str, int], tuple[int, int]]]
) -> MatrixT:
    matrix_x = len(coeffs) + 2

    matrix: MatrixT = []
    for eq in equations:
        to_add: MatrixRowT = [0] * matrix_x

        for coeff, value in eq[0].items():
            to_add[coeffs.index(coeff)] = value

        to_add[-2] = eq[1][0]
        to_add[-1] = eq[1][1]

        matrix.append(to_add)

    return matrix


def solve(data: str, wanted: str) -> int | str:
    equations, coeffs = parse_coordinates(data)

    matrix = build_matrix(coeffs, equations)
    eliminate(matrix, len(coeffs))

    col = coeffs.index(wanted)
    for row in matrix:
        if row[col] == 1 and row[: len(coeffs)].count(0) == len(coeffs) - 1:
            return f"{row[-2]},{row[-1]}"

    raise RuntimeError(f"{wanted} could not be resolved")


def part1(data: str) -> int | str:
    return solve(data, WANTED_ITEM_PART_1)


def part2(data: str) -> int | str:
    return solve(data, WANTED_ITEM_PART_2)
