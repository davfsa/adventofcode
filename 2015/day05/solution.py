"""Day 5: https://adventofcode.com/2015/day/5

Paste your input into input.txt, then: aoc run 5 -y 2015
"""

import re

from aoc.utils import lines

THREE_VOWELS_REGEX = re.compile(r"([aeiou].*){3}")
DUPLICATE_REGEX = re.compile(r"(.)\1+")
BANNED_WORDS_REGEX = re.compile(r"(ab|cd|pq|xy)")

REPEATING_LETTER_WITH_ONE_IN_MIDDLE_REGEX = re.compile(r"(.).\1")
DUPLICATE_TWICE_REGEX = re.compile(r"(..).*\1")


def part1(data: str) -> int | str:
    rows = lines(data)

    count = 0
    for row in rows:
        count += (
            1
            if (
                THREE_VOWELS_REGEX.search(row)
                and DUPLICATE_REGEX.search(row)
                and not BANNED_WORDS_REGEX.search(row)
            )
            else 0
        )

    return count


def part2(data: str) -> int | str:
    rows = lines(data)

    count = 0
    for row in rows:
        count += (
            1
            if (
                REPEATING_LETTER_WITH_ONE_IN_MIDDLE_REGEX.search(row)
                and DUPLICATE_TWICE_REGEX.search(row)
            )
            else 0
        )

    return count
