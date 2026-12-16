#!/usr/bin/env python3
"""Write the bed's one-line excuse to the entry output file."""

import os
import sys

LINE = (
    "I would release you, but you set three alarms, ignored two, and "
    "negotiated with the third like a hostage \u2014 I'm just respecting "
    "the deal you made at 6:47."
)


def validate(text: str) -> str:
    """Return text if it is a single line of 1-280 characters."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    return text


def output_path() -> str:
    """Resolve where entry.txt goes.

    ENTRY_OUT wins when set (exact file path). Otherwise a
    MAKEFUN_OUTPUT_DIR directory, when provided by the harness, gets
    entry.txt inside it. With neither set, the default is unchanged:
    /output/entry.txt.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    line = validate(LINE)

    if "--verify" in args:
        print(f"{len(line)} characters, single line: OK")
        print(line)
        return 0

    out_path = output_path()
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
