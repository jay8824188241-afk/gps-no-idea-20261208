#!/usr/bin/env python3
"""Destination Relocated: one calm line from a GPS that refuses to admit defeat.

The unit's whole strategy for being lost is confidence: it never panics,
it simply redefines success until the driver is already there. This program
emits that single spoken line and guards it against the entry gate before
writing anything out.
"""

import sys
from pathlib import Path

# First draft of the spoken line (kept in code so the revision below is
# visible as a deliberate polish, not a silent swap).
DRAFT_LINE = "In 300 feet, turn left onto a road I have just invented for us."

# Revised line: instead of inventing a road, the unit takes the bolder
# way out -- it uses its most familiar announcement, declares the trip
# complete, and cheerfully relocates the destination to wherever the
# lost driver already is, framing the surrender as a courtesy.
SPOKEN_LINE = (
    "You have arrived at your destination, which I have moved "
    "to this exact parking lot for your convenience."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200
DEFAULT_DESTINATION = Path("/output/entry.txt")


def check_spoken_line(line: str) -> None:
    """Raise ValueError if the line would fail the gate or the voice test."""
    if not (GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS):
        raise ValueError(
            f"line is {len(line)} characters; gate allows "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("a GPS announcement is one spoken line, not several")
    if line != line.strip():
        raise ValueError("line carries stray leading or trailing whitespace")
    if not line.endswith("."):
        raise ValueError("a finished announcement ends with a full stop")


def emit(destination: Path) -> str:
    """Validate the line, write it as UTF-8, and return what was written."""
    check_spoken_line(SPOKEN_LINE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SPOKEN_LINE, encoding="utf-8")
    return SPOKEN_LINE


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_DESTINATION
    written = emit(destination)
    print(f"wrote {len(written)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
