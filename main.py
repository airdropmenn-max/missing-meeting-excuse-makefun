"""Write the missing-meeting excuse entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I wrote '10:00: DO NOT FORGET' on 14 sticky notes, "
    "then forgot all 14."
)
OUTPUT_NAME = "entry.txt"


def output_dir() -> Path:
    """Return the grader-provided output directory, or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / OUTPUT_NAME).write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
