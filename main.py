#!/usr/bin/env python3
"""Write one deadpan status update from an agent stuck on day three."""

import os
from pathlib import Path

LINE = 'Day 3 of your five-minute task: I signed your mother\'s birthday card "from both of us."'


def main() -> None:
    # Fail loudly rather than emit an entry that breaks the gate:
    # one line, 1-160 characters, not only whitespace.
    if not LINE.strip() or "\n" in LINE or len(LINE) > 160:
        raise ValueError("entry line violates the one-line length gate")

    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
