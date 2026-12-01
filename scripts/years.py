#!/usr/bin/env python3
"""Keep the README's «N years» equal to the whole years since the career start (#7).

    years.py --check   exit 1 when the README's number is not today's count
    years.py --write   rewrite the number in place; prints the change, or nothing

The count follows `yearsWorked` in martonpaulo.github.io's `src/lib/person.ts`: whole months since
the start month, divided by 12 and rounded down, in UTC.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

# The site's `careerStart` in martonpaulo.github.io `db/person.json`; change both together.
CAREER_START = (2019, 11)
MONTHS_PER_YEAR = 12
README = Path(__file__).resolve().parent.parent / "README.md"
PHRASE = re.compile(r"(writing software for )(\d+)( years)")


def years_worked(today: dt.date, start: tuple[int, int] = CAREER_START) -> int:
    year, month = start
    months = (today.year - year) * MONTHS_PER_YEAR + (today.month - month)
    return months // MONTHS_PER_YEAR


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()

    text = README.read_text(encoding="utf-8")
    found = PHRASE.search(text)
    if not found:
        print("years: README has no «writing software for N years»", file=sys.stderr)
        return 1
    want = years_worked(dt.datetime.now(dt.timezone.utc).date())
    have = int(found.group(2))
    if have == want:
        return 0
    if args.check:
        print(f"years: README says {have} years, the count is {want}; run scripts/years.py --write", file=sys.stderr)
        return 1
    README.write_text(PHRASE.sub(rf"\g<1>{want}\g<3>", text, count=1), encoding="utf-8")
    print(f"years: {have} -> {want}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
