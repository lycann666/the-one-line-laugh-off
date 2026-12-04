#!/usr/bin/env python3
"""The One-Line Laugh-Off — entry program (program/v1).

Writes a single funny line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set), UTF-8, no trailing newline.
"""

import os

LINE = "Spotify's algorithm knows my mood better than my therapist does, and it charges me less to tell me I'm sad."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Self-check: read back and fail hard on any drift from the exact line.
    with open(path, "rb") as f:
        written = f.read()
    expected = LINE.encode("utf-8")
    if written != expected:
        raise SystemExit(
            f"entry.txt drifted from the winning line: "
            f"got {len(written)} bytes, expected {len(expected)} bytes"
        )
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line length {len(LINE)} outside the 1-200 gate")


if __name__ == "__main__":
    main()
