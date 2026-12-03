"""Day 2: https://adventofcode.com/2026/day/2

Paste your input into input.txt, then: uv run aoc run 2
"""

import typing
from collections.abc import Iterable

type SequenceItemsT = typing.Literal["r", "o", "y", "g", "b", "v"]

SEQUENCE: list[SequenceItemsT] = ["r", "o", "y", "g", "b", "v"]
SEQUENCE_INDEX: dict[SequenceItemsT, int] = {
    v: i for i, v in enumerate[SequenceItemsT](SEQUENCE)
}


def part1(data: Iterable[SequenceItemsT]) -> int | str:
    current: SequenceItemsT = "r"

    total = 0
    for i in data:
        current_index = SEQUENCE_INDEX[current]
        next_index = SEQUENCE_INDEX[i]

        dist = next_index - current_index
        if dist <= 0:
            dist = dist + len(SEQUENCE)

        total += dist
        current = i

    return total


def part2(data: Iterable[SequenceItemsT]) -> int | str:
    instructions_count: dict[SequenceItemsT, int] = {}
    for c in data:
        instructions_count[c] = instructions_count.get(c, 0) + 1

    total = 0
    current: SequenceItemsT = "r"
    while instructions_count:
        chosen = current
        cost = len(SEQUENCE)
        for _ in range(len(SEQUENCE)):
            if instructions_count.get(chosen):
                break

            chosen = SEQUENCE[(SEQUENCE_INDEX[chosen] + 1) % len(SEQUENCE)]
            cost -= 1

            if cost == 0:
                raise RuntimeError("Input is wrong, we somehow have cost 0?")

        total += cost
        current = chosen

        instructions_count[chosen] = instructions_count[chosen] - 1
        if instructions_count[chosen] <= 0:
            instructions_count.pop(chosen)

    return total
