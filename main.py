#!/usr/bin/env python3
"""Write the office printer's one-line defence to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I didn't jam; I'm holding page 12 hostage until someone admits "
    "this 'surprise' deadline has been on the calendar since Tuesday."
)


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
