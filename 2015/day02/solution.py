"""Day 2: https://adventofcode.com/2015/day/2

Paste your input into input.txt, then: aoc run 2 -y 2015
"""

from aoc.utils import lines


def calculate_area(w: int, h: int, l: int) -> int:
    return 2 * l * w + 2 * w * h + 2 * h * l


def part1(data: str) -> int | str:
    rows = lines(data)

    area = 0
    for i in rows:
        sizes = [int(n) for n in i.split("x")]
        w, h, l = sizes
        area += calculate_area(w, h, l)

        x, y = sorted(sizes)[:2]
        area += x * y

    return area


def part2(data: str) -> int | str:
    rows = lines(data)

    length = 0
    for i in rows:
        sizes = [int(n) for n in i.split("x")]
        w, h, l = sizes

        x, y = sorted(sizes)[:2]
        around = x * 2 + y * 2
        length += around

        bow = w * h * l
        length += bow

    return length
