#!/usr/bin/env python3
"""Write the one-line 2027 chaos forecast for the make.fun bounty.

The forecast is a seven-minute scene: a paycheck lands, rent takes
more than the paycheck, and the bank immediately offers credit to
cover the resulting overdraft fee.
"""

import os
from pathlib import Path

FORECAST = (
    "In 2027 my $1,842 paycheck lands at 9:00, rent takes $1,900 "
    "at 9:04, and by 9:07 the bank offers a loan for the overdraft fee."
)


def main() -> None:
    if not 1 <= len(FORECAST) <= 140 or "\n" in FORECAST:
        raise ValueError("forecast must be one line of 1 to 140 characters")
    os.umask(0o022)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    temporary = output_dir / ".entry.txt.tmp"
    temporary.write_text(FORECAST + "\n", encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
