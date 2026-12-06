"""Command line entry point: `uv run aoc run [day] [-y YEAR]`."""

from __future__ import annotations

import argparse
import collections.abc
import subprocess
import time
import tracemalloc

import requests

from aoc.config import config
from aoc.days import get_day, init_year, last_day, latest_year, today

BASE_URL = "https://adventofcode.com"
USER_AGENT = "Dav's AOC Helper/1.0 (+https://github.com/davfsa/adventofcode)"


def day_arg(value: str | None, year: int) -> int:
    if value is not None:
        return int(value)

    if (day := today(year)) is None:
        raise SystemExit(
            f"No {year} puzzle today (December 1-{last_day(year)}, US Eastern time); pass a day number."
        )

    return day


def cmd_run(args: argparse.Namespace) -> None:
    day = get_day(args.year, day_arg(args.day, args.year))
    data = day.input_text
    module = day.load_solution()
    print(f"{day.year} day {day.number}")

    for part in [args.part] if args.part else [1, 2]:
        solve = getattr(module, f"part{part}")
        start = time.perf_counter()
        result = solve(data)
        stats = f"{(time.perf_counter() - start) * 1000:.1f} ms"
        if args.memory:
            stats += f", {peak_memory(solve, data)} peak"
        print(f"  part {part}: {result}  ({stats})")


def peak_memory(solve: collections.abc.Callable[[str], object], data: str) -> str:
    """Peak memory of a separate run, since tracemalloc would slow the timed one."""
    tracemalloc.start()
    solve(data)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    if peak < 1024:
        return f"{peak} B"
    return f"{peak / 1024:.1f} KiB" if peak < 2**20 else f"{peak / 2**20:.1f} MiB"


def cmd_init(args: argparse.Namespace) -> None:
    created = init_year(args.year)
    print(f"{args.year}: days 1-{last_day(args.year)} ready, {len(created)} new files")


def cmd_submit(args: argparse.Namespace) -> None:
    day = get_day(args.year, day_arg(args.day, args.year))
    subprocess.run(["git", "add", day.path], check=True)
    subprocess.run(
        ["git", "commit", "-m", f"chore({args.year}): day {day.number}"], check=True
    )

    print(f"Commited {args.year}, day {day.number}")


def cmd_get(args: argparse.Namespace) -> None:
    if not config.session_cookie:
        print("Session cookie not set in config.toml")
        return

    day = get_day(args.year, day_arg(args.day, args.year))

    req = requests.get(
        BASE_URL + f"/{day.year}/day/{day.number}/input",
        headers={"User-Agent": USER_AGENT},
        cookies={"session": config.session_cookie},
    )
    if req.status_code != 200:
        print(f"Non 200 status code: {req.status_code} - {req.text}")
        return

    day.input_path.write_text(req.text)
    print(f"{day.year}, day {day.number}: input written")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code helper")
    sub = parser.add_subparsers(required=True)
    year_args = {
        "type": int,
        "default": latest_year(),
        "help": "puzzle year (default: latest AoC)",
    }

    r = sub.add_parser("run", help="run solution.py on input.txt")
    r.add_argument("day", nargs="?", help="day number (default: today)")
    r.add_argument("-y", "--year", **year_args)
    r.add_argument("--part", type=int, choices=[1, 2])
    r.add_argument(
        "--memory",
        action="store_true",
        help="also report peak memory (runs each part twice)",
    )
    r.set_defaults(func=cmd_run)

    i = sub.add_parser(
        "init", help="create day folders with stub solution.py and empty input.txt"
    )
    i.add_argument("-y", "--year", **year_args)
    i.set_defaults(func=cmd_init)

    c = sub.add_parser("commit", help="commit a specific day to git")
    c.add_argument("day", nargs="?", help="day number (default: today)")
    c.add_argument("-y", "--year", **year_args)
    c.set_defaults(func=cmd_submit)

    g = sub.add_parser("get", help="get the input for a specific day")
    g.add_argument("day", nargs="?", help="day number (default: today)")
    g.add_argument("-y", "--year", **year_args)
    g.set_defaults(func=cmd_get)

    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
