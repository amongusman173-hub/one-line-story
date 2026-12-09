#!/usr/bin/env python3
"""Write a one-line story to a file.

By default the story goes to /output/entry.txt, and /output is created when
it is missing. Set STORY_OUTPUT_DIR to write somewhere else instead.
"""

import os
from pathlib import Path

STORY_LINE = (
    "He taught her to bait the hook the summer his hands shook; "
    "last spring she baited his for him, and neither of them said anything."
)


def output_dir() -> Path:
    """Return the directory to write into, honouring STORY_OUTPUT_DIR."""
    override = os.environ.get("STORY_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)

    entry = directory / "entry.txt"
    entry.write_text(STORY_LINE + "\n", encoding="utf-8")

    print(f"Wrote {entry}")


if __name__ == "__main__":
    main()
