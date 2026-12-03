"""Day 3: https://adventofcode.com/2015/day/3

Paste your input into input.txt, then: aoc run 3 -y 2015
"""


def part1(data: str) -> int | str:
    visited: set[tuple[int, int]] = set()
    visited.add((0, 0))

    current_pos = [0, 0]
    for direction in data:
        if direction == ">":
            current_pos[1] += 1
        elif direction == "<":
            current_pos[1] -= 1
        elif direction == "^":
            current_pos[0] += 1
        elif direction == "v":
            current_pos[0] -= 1
        else:
            continue

        visited.add(tuple(current_pos))

    return len(visited)


def part2(data: str) -> int | str:
    visited: set[tuple[int, int]] = set()
    visited.add((0, 0))

    current_pos = [[0, 0], [0, 0]]
    turn = 0
    for direction in data:
        if direction == ">":
            current_pos[turn][1] += 1
        elif direction == "<":
            current_pos[turn][1] -= 1
        elif direction == "^":
            current_pos[turn][0] += 1
        elif direction == "v":
            current_pos[turn][0] -= 1
        else:
            continue

        visited.add(tuple(current_pos[turn]))
        turn = 0 if turn == 1 else 1

    return len(visited)
