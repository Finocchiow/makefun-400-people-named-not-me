#!/usr/bin/env python3
"""Write one works-on-my-machine confession to /output/entry.txt.

The joke stacks three concrete hard-coded sins (username, timezone,
and the folder I swore I'd rename) and saves the victims for last:
400 people named not-me. That punchline also pays the entry title,
and there is no second mechanism competing with the confession.
"""
import os
from pathlib import Path

LINE = (
    "Works on my machine: I hard-coded my laptop's username, timezone, "
    "and the folder I swore I'd rename, then shipped it to 400 people "
    "named not-me."
)


def check_line(line: str) -> str:
    """Return the line unchanged when it fits the one-line gate.

    The gate is 1-280 characters on a single line. The three sins
    have to land in one breath before the not-me punchline, so the
    check guards length and line breaks and nothing else.
    """
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate is 1-280")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def main() -> None:
    line = check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(f"{len(line)} characters: {line}")


if __name__ == "__main__":
    main()
