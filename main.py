#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name, and nothing else, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13 standard library only. Deterministic: same bytes every run.

The name: "The Unwritten Ending" — the last encounter is the ending
itself, and it was never written down, so no one knows how it ends.
Three plain words, epic when said aloud, memorable, and free of the
familiar fantasy parts (no king, lord, shadow, dark or void).
"""

import os
import stat
import sys

NAME = "The Unwritten Ending"

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 60
MIN_WORDS = 1
MAX_WORDS = 3


def main() -> int:
    text = NAME

    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    words = text.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise SystemExit(f"entry must be {MIN_WORDS}-{MAX_WORDS} words, got {len(words)}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)

    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Read-back self-check: the file must hold exactly the entry, no more.
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("read-back mismatch: entry.txt does not match the entry")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit(f"entry.txt mode is {oct(mode)}, expected 0o644")

    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
