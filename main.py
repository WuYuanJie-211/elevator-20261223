#!/usr/bin/env python3
"""Write the elevator excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "I stalled mid-shaft because the man with the umbrella kept poking "
    "my light curtain, so I disabled the alarm."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-160")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify-after-write: read the file back and assert it round-trips.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise RuntimeError(f"read-back mismatch: {written!r}")


if __name__ == "__main__":
    write_entry()
