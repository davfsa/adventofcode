"""Day 6: https://adventofcode.com/2026/day/6

Paste your input into input.txt, then: uv run aoc run 6
"""

import math

from aoc.utils import lines

WANTED_LIGHT_ID = "2026"

# (x, y)
ID_1_POS = (47, 30)
ID_2_POS = (29, 59)
ID_3_POS = (56, 35)


def parse_connections(data: str) -> dict[str, set[str]]:
    rows = lines(data)

    connections: dict[str, set[str]] = {}
    for row in rows:
        main, conns = row.split("-")
        nums = conns.split(",")

        main_connections = connections.get(main, set())
        main_connections.update(nums)
        connections[main] = main_connections

        for num in nums:
            num_connections = connections.get(num, set())
            num_connections.add(main)
            connections[num] = num_connections

    return connections


def find_diagonal_next_point(
    current_point: str, points_visited: set[str], connections: dict[str, set[str]]
) -> tuple[str, set[str]]:
    next_points = connections[current_point] - points_visited

    for conn_a in next_points:
        for conn_b in next_points:
            if conn_a == conn_b:
                continue

            points_a = connections[conn_a]
            points_b = connections[conn_b]
            point = list((points_a & points_b) - {current_point})

            if point and point[0] != current_point:
                return point[0], {conn_a, conn_b}

    raise RuntimeError("No common point found")


def part1(data: str) -> int | str:
    connections = parse_connections(data)

    start_corner = min(connections.items(), key=lambda c: len(c[1]))[0]

    current_point = start_corner
    points_visited = set()
    for i in range(int(math.sqrt(len(connections)) // 2)):
        current_point, points_visited = find_diagonal_next_point(
            current_point, points_visited, connections
        )

    return current_point


def bfs_distances(start: str, connections: dict[str, set[str]]) -> dict[str, int]:
    distances = {start: 0}
    queue = [start]
    distance = 0
    while queue:
        new_queue = []
        distance += 1

        for item in queue:
            conns = connections[item]
            for conn in conns:
                if conn not in distances:
                    new_queue.append(conn)
                    distances[conn] = distance

        queue = new_queue

    return distances


def calculate_rc(
    point: str,
    costs_corner_a: dict[str, int],
    costs_corner_b: dict[str, int],
    side: int,
) -> tuple[int, int]:
    c = int((costs_corner_a[point] - costs_corner_b[point] + side) // 2)
    r = costs_corner_a[point] - c

    return r, c


def rotate(point: tuple[int, int], mirror: bool, rotations: int) -> tuple[int, int]:
    r, c = point

    if mirror:
        c = -c

    for i in range(rotations):
        new_r = c

        c = -r
        r = new_r

    return r, c


def part2(data: str) -> int | str:
    connections = parse_connections(data)

    corners = tuple(
        p[0] for p in sorted(connections.items(), key=lambda c: len(c[1]))[:4]
    )

    corner_a = corners[0]
    costs_corner_a = bfs_distances(corner_a, connections)

    corner_b, _ = min(
        ((corner, costs_corner_a[corner]) for corner in corners if corner != corner_a),
        key=lambda i: i[1],
    )
    corner_b_cost_view_a = costs_corner_a[corner_b]
    costs_corner_b = bfs_distances(corner_b, connections)

    point_1 = calculate_rc("1", costs_corner_a, costs_corner_b, corner_b_cost_view_a)
    point_2 = calculate_rc("2", costs_corner_a, costs_corner_b, corner_b_cost_view_a)
    point_3 = calculate_rc("3", costs_corner_a, costs_corner_b, corner_b_cost_view_a)
    point_wanted = calculate_rc(
        WANTED_LIGHT_ID, costs_corner_a, costs_corner_b, corner_b_cost_view_a
    )

    for mirror in (False, True):
        for rotations in range(4):
            r_point1, c_point1 = rotate(point_1, mirror, rotations)

            r_shift, c_shift = (ID_1_POS[0] - r_point1, ID_1_POS[1] - c_point1)

            rotated_point_2 = rotate(point_2, mirror, rotations)
            rpoint2_shifted = (
                rotated_point_2[0] + r_shift,
                rotated_point_2[1] + c_shift,
            )
            if rpoint2_shifted != ID_2_POS:
                continue

            rotated_point_3 = rotate(point_3, mirror, rotations)
            rpoint_3_shifted = (
                rotated_point_3[0] + r_shift,
                rotated_point_3[1] + c_shift,
            )
            if rpoint_3_shifted != ID_3_POS:
                continue

            rotated_point_wanted = rotate(point_wanted, mirror, rotations)
            rpoint_wanted_shifted = (
                rotated_point_wanted[0] + r_shift,
                rotated_point_wanted[1] + c_shift,
            )
            return f"{rpoint_wanted_shifted[0]},{rpoint_wanted_shifted[1]}"

    raise RuntimeError("Not found?")
