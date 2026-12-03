"""Day 1: https://adventofcode.com/2015/day/1

Paste your input into input.txt, then: aoc run 1 -y 2015
"""

from aoc.utils import ints, lines


def part1(data: str) -> int | str:
    floor = 0
    for direction in data:
        if direction == "(":
            floor += 1
        elif direction == ")":
            floor -= 1

    return floor


def part2(data: str) -> int | str:
    floor = 0
    for pos, i in enumerate(data, start=1):
        if i == "(":
            floor += 1
        elif i == ")":
            floor -= 1

        if floor < 0:
            return pos

    return -1