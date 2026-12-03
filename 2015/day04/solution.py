"""Day 4: https://adventofcode.com/2015/day/4

Paste your input into input.txt, then: aoc run 4 -y 2015
"""

import hashlib


def find_hash_int(data: str, *, leading_zeros: int) -> int:
    n = 0
    zeros = "0" * leading_zeros

    while True:
        input = data + str(n)
        result = hashlib.md5(input.encode()).hexdigest()
        if result[:leading_zeros] == zeros:
            break

        n += 1

    return n


def part1(data: str) -> int | str:
    return find_hash_int(data, leading_zeros=5)


def part2(data: str) -> int | str:
    return find_hash_int(data, leading_zeros=6)
