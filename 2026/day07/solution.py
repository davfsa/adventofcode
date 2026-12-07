"""Day 7: https://adventofcode.com/2026/day/7

Paste your input into input.txt, then: uv run aoc run 7
"""

import re
import typing
from collections import defaultdict

from aoc.utils import lines

WANTED_ITEM_PART_1 = "SHOVEL"
WANTED_ITEM_PART_2 = "X"

type CoordinatesDict = dict[str, list[Coordinate]]
type VisitedDict = dict[str, ExactCoordinate | None]


class AlreadyVisited(Exception): ...


class UnableToResolve(Exception): ...


def resolve(
    item: str, coordinates: CoordinatesDict, visited: VisitedDict
) -> ExactCoordinate:
    if item in visited:
        result = visited[item]
        if not result:
            raise AlreadyVisited

        return result

    visited[item] = None

    for i, coord in enumerate(coordinates[item], start=1):
        try:
            result = coord.resolve(coordinates, visited)
            visited[item] = result
            return result

        except AlreadyVisited, UnableToResolve:
            continue

    del visited[item]

    raise UnableToResolve(f"Unable to resolve {item}")


class Coordinate(typing.Protocol):
    def resolve(
        self, coordinates: CoordinatesDict, visited: VisitedDict
    ) -> ExactCoordinate: ...


class ExactCoordinate(typing.NamedTuple):
    x: int
    y: int

    def resolve(
        self, coordinates: CoordinatesDict, visited: VisitedDict
    ) -> ExactCoordinate:
        return self


class OffsetCoordinate(typing.NamedTuple):
    x_offset: int
    y_offset: int
    item: str

    def resolve(
        self, coordinates: CoordinatesDict, visited: VisitedDict
    ) -> ExactCoordinate:
        coords = resolve(self.item, coordinates, visited)

        return ExactCoordinate(coords.x + self.x_offset, coords.y + self.y_offset)


class MidPointCoordinate(typing.NamedTuple):
    item_a: str
    item_b: str

    def resolve(
        self, coordinates: CoordinatesDict, visited: VisitedDict
    ) -> ExactCoordinate:
        coords_a = resolve(self.item_a, coordinates, visited)
        coords_b = resolve(self.item_b, coordinates, visited)

        return ExactCoordinate(
            int((coords_a.x + coords_b.x) // 2), int((coords_a.y + coords_b.y) // 2)
        )


class OneOfMidPointCoordinate(typing.NamedTuple):
    obj: str
    item: str

    def resolve(
        self, coordinates: CoordinatesDict, visited: VisitedDict
    ) -> ExactCoordinate:
        coords_obj = resolve(self.obj, coordinates, visited)
        coords_item = resolve(self.item, coordinates, visited)

        dist_x = coords_obj.x - coords_item.x
        dist_y = coords_obj.y - coords_item.y

        return ExactCoordinate(coords_obj.x + dist_x, coords_obj.y + dist_y)


class SameAsCoordinate(typing.NamedTuple):
    this_item: str
    others: list[str]

    def resolve(
        self, coordinates: CoordinatesDict, visited: VisitedDict
    ) -> ExactCoordinate:
        for item in self.others:
            if item == self.this_item:
                continue

            try:
                return resolve(item, coordinates, visited)
            except UnableToResolve, AlreadyVisited:
                continue

        raise UnableToResolve(f"Unable to resolve {self.this_item}")


_INSTRUCTION_REGEX = re.compile(r"^(\w+) (is at|is between|is) (.+)$")
_EXACT_COORDINATE_REGEX = re.compile(r"^(\d+),(\d+)$")
_OFFSET_COORDINATE_REGEX = re.compile(r"^([+-]\d+),([+-]\d+) from (\w+)$")
_MID_POINT_REGEX = re.compile(r"^(\w+) and (\w+)$")


def parse_coordinates(data: str) -> CoordinatesDict:
    rows = lines(data)

    parsed: CoordinatesDict = defaultdict(list)
    betweens: dict[tuple[str, str], list[str]] = defaultdict(list)

    for row in rows:
        match = _INSTRUCTION_REGEX.search(row)
        if not match:
            raise RuntimeError(f"Unable to parse instruction: {row}")

        obj, variant, raw_coords = match.groups()

        instruction: Coordinate
        match variant:
            case "is at":
                match = _EXACT_COORDINATE_REGEX.search(raw_coords)
                if not match:
                    raise RuntimeError(f"Unable to parse coords: {raw_coords}")

                x, y = match.groups()
                instruction = ExactCoordinate(int(x), int(y))

            case "is between":
                match = _MID_POINT_REGEX.search(raw_coords)
                if not match:
                    raise RuntimeError(f"Unable to parse coords: {raw_coords}")

                item_a, item_b = match.groups()

                parsed[item_a].append(OneOfMidPointCoordinate(obj, item_b))
                parsed[item_b].append(OneOfMidPointCoordinate(obj, item_a))

                item_1, item_2 = sorted((item_a, item_b))
                between_list = betweens[(item_1, item_2)]
                between_list.append(obj)

                parsed[obj].append(SameAsCoordinate(obj, between_list))

                instruction = MidPointCoordinate(item_a, item_b)

            case "is":
                match = _OFFSET_COORDINATE_REGEX.search(raw_coords)
                if not match:
                    raise RuntimeError(f"Unable to parse coords: {raw_coords}")

                x_offset, y_offset, item = match.groups()

                parsed[item].append(
                    OffsetCoordinate(-int(x_offset), -int(y_offset), obj)
                )

                instruction = OffsetCoordinate(int(x_offset), int(y_offset), item)
            case _:
                raise RuntimeError(f"Invalid position variant: {row}")

        parsed[obj].append(instruction)

    return parsed


def part1(data: str) -> int | str:
    coordinates = parse_coordinates(data)

    coords = resolve(WANTED_ITEM_PART_1, coordinates, {})

    return f"{coords.x},{coords.y}"


def part2(data: str) -> int | str:
    coordinates = parse_coordinates(data)

    coords = resolve(WANTED_ITEM_PART_2, coordinates, {})

    return f"{coords.x},{coords.y}"
