#!/usr/bin/env python3
"""One Percent, One Last Line.

Ten candidates were drafted in CANDIDATES.md. The pick gives the dying
phone one last act of service: it takes the owner's 43,817 unread
emails down with it, and the two-word punch "inbox zero" lands last.
The revision opened on the dying moment itself, made the number
specific, and cut filler so the final beat hits clean. Writes the
single line (91 characters, gate limit 159) to entry.txt.
"""

import os

LINE = (
    "One percent left, and I'm taking your 43,817 unread emails "
    "with me. Finally — inbox zero."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 159, f"entry is {len(LINE)} characters, limit is 159"
    assert LINE.strip(), "entry must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        pass  # grader-owned mount; the directory mode is not ours to set

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
