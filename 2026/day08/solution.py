"""Day 8: https://adventofcode.com/2026/day/8

Paste your input into input.txt, then: uv run aoc run 8
"""

import math

from aoc.utils import lines


def part1(data: str) -> int | str:
    rows = lines(data)
    seed = rows[0].split(": ")[1]
    passwd_start = int(rows[1].split(": ")[1])
    passwd_length = int(rows[2].split(": ")[1])

    computed = seed
    counter = 0
    while len(computed) < passwd_start + passwd_length:
        computed += computed[counter : counter * 2 + 1][::-1]
        counter += 1

    return computed[passwd_start - 1 : passwd_start + passwd_length - 1]


def part2(data: str) -> int | str:
    rows = lines(data)
    seed = rows[0].split(": ")[1]
    passwd_start = int(rows[1].split(": ")[1]) + 100000000000000
    passwd_length = int(rows[2].split(": ")[1])

    passwd = ""
    for i in range(passwd_length):
        char_pos = passwd_start + i
        while char_pos > len(seed):
            step = math.ceil((math.sqrt(8 * char_pos - 8 * len(seed) + 1) - 1) / 2)
            char_pos = (len(seed) + int((step**2 + step) / 2)) + step - char_pos

        passwd += seed[char_pos - 1]

    return passwd
