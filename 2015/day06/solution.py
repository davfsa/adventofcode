"""Day 6: https://adventofcode.com/2015/day/6

Paste your input into input.txt, then: aoc run 6 -y 2015
"""

import re

from aoc.utils import lines

GRID_SIZE = 1000

INSTRUCTION_PARSE_REGEX = re.compile(
    r"(turn off|turn on|toggle) (\d+),(\d+) through (\d+),(\d+)"
)


def parse_instructions(data: str) -> tuple[str, int, int, int, int]:
    parsed_instruction = INSTRUCTION_PARSE_REGEX.fullmatch(data)
    if not parsed_instruction:
        raise RuntimeError(f"Invalid instruction: {data!r}")

    instruction, from_x, from_y, to_x, to_y = parsed_instruction.groups()
    from_x = int(from_x)
    from_y = int(from_y)
    to_x = int(to_x)
    to_y = int(to_y)

    return instruction, from_x, from_y, to_x, to_y


def part1(data: str) -> int | str:
    rows = lines(data)

    lights: list[list[bool]] = [
        [False for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)
    ]
    active = 0

    for row in rows:
        instruction, from_x, from_y, to_x, to_y = parse_instructions(row)

        for i in range(from_x, to_x + 1):
            for j in range(from_y, to_y + 1):
                before = lights[i][j]

                match instruction:
                    case "turn on":
                        lights[i][j] = True
                        if not before:
                            active += 1

                    case "turn off":
                        lights[i][j] = False
                        if before:
                            active -= 1

                    case "toggle":
                        lights[i][j] = not before
                        active += -1 if before else 1

    return active


def part2(data: str) -> int | str:
    rows = lines(data)

    lights: list[list[int]] = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    level = 0

    for row in rows:
        instruction, from_x, from_y, to_x, to_y = parse_instructions(row)

        for i in range(from_x, to_x + 1):
            for j in range(from_y, to_y + 1):
                match instruction:
                    case "turn on":
                        lights[i][j] += 1
                        level += 1

                    case "turn off":
                        if lights[i][j] > 0:
                            lights[i][j] -= 1
                            level -= 1

                    case "toggle":
                        lights[i][j] += 2
                        level += 2

    return level
