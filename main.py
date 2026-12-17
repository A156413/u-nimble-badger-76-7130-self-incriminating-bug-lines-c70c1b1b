#!/usr/bin/env python3
"""Self-incriminating bug-report subject line entry.

Writes one funny subject line to /output/entry.txt (the file the
grader reads) and also prints it, so a local run shows the entry.
"""

import os

LINE = (
    "App deleted all 4,000 of my photos the moment I tapped "
    "'Yes, delete all 4,000 photos'"
)


def verify(line: str) -> str:
    """Self-check against the gate: one line, 1-200 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, cap is 200"
    return line


def main() -> None:
    line = verify(LINE)
    print(line)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local runs may not be able to create /output; the printed
        # line above is still the entry for inspection.
        pass


if __name__ == "__main__":
    main()
