"""Locating days and their solution modules on disk."""

from __future__ import annotations

import importlib.util
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import ModuleType

REPO_ROOT = Path(__file__).resolve().parent.parent
EASTERN = timezone(timedelta(hours=-5))  # puzzles unlock at midnight US Eastern
SOLUTION_TEMPLATE = Path(__file__).with_name("solution_template.py")


def last_day(year: int) -> int:
    return 12 if year >= 2025 else 25  # AoC shrank to 12 days in 2025


def latest_year() -> int:
    """Most recent AoC year: this year once December starts, else last year."""
    now = datetime.now(EASTERN)
    return now.year if now.month == 12 else now.year - 1


def day_dir(year: int, day: int, root: Path = REPO_ROOT) -> Path:
    return root / str(year) / f"day{day:02d}"


def init_year(year: int, root: Path = REPO_ROOT) -> list[Path]:
    """Create stub day folders for `year`, keeping existing files. Returns the files created."""
    stub = SOLUTION_TEMPLATE.read_text()
    created = []
    for day in range(1, last_day(year) + 1):
        path = day_dir(year, day, root)
        path.mkdir(parents=True, exist_ok=True)
        solution = stub.replace("{year}", str(year)).replace("{day}", str(day))
        for file, content in (
            (path / "solution.py", solution),
            (path / "input.txt", ""),
        ):
            if not file.exists():
                file.write_text(content)
                created.append(file)
    return created


@dataclass(frozen=True)
class Day:
    year: int
    number: int
    path: Path

    @property
    def input_path(self) -> Path:
        return self.path / "input.txt"

    @property
    def input_text(self) -> str:
        path = self.input_path
        text = path.read_text() if path.exists() else ""
        if not text.strip():
            raise SystemExit(
                f"{path.relative_to(self.path.parent.parent)} is missing or empty. Run `aoc get`"
            )
        return text

    def load_solution(self) -> ModuleType:
        path = self.path / "solution.py"
        spec = importlib.util.spec_from_file_location(
            f"aoc{self.year}_day{self.number:02d}_solution", path
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module


def today(year: int) -> int | None:
    """Today's puzzle number, if it's December 1-last_day of `year` in US Eastern time."""
    now = datetime.now(EASTERN)
    return (
        now.day
        if now.year == year and now.month == 12 and now.day <= last_day(year)
        else None
    )


def get_day(year: int, day: int, root: Path = REPO_ROOT) -> Day:
    path = day_dir(year, day, root)
    if not path.exists():
        raise SystemExit(
            f"Day {day} of {year} not found at {path}. Days run 1-{last_day(year)}."
        )

    return Day(year, day, path)
