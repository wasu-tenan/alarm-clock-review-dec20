"""Write the one-line alarm clock review to the output directory.

The entry is a single review line, at most 140 characters, naming the
exact clock, its alarm time and its snooze button before the twist.
"""

import os
from pathlib import Path

REVIEW = (
    "★★☆☆☆ Braun AB1, 6:30: my thumb polished its snooze button "
    "smooth as soap, negotiating my surrender in 9-minute installments."
)


def main() -> None:
    """Write REVIEW as entry.txt under MAKEFUN_OUTPUT_DIR (default /output)."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
