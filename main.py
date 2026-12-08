#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes the entry line to entry.txt. stdlib only, deterministic.

Output location: $MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise
/output/entry.txt, falling back to ./output/entry.txt when /output is
not writable.
"""

import os
import stat
import sys

LINE = (
    "The $2 is already locked in escrow and pays the top 3 with or "
    "without you — one free line before 06:30 is your claim on it."
)

MIN_CHARS = 1
MAX_CHARS = 160


def output_path() -> str:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main() -> int:
    # Pre-write gate: the line must be exactly one line, 1-160 chars.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be exactly one line", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(
            f"error: entry line is {len(LINE)} chars, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

    # Post-write verification: re-read the file and require its exact
    # content to be the entry line plus one trailing newline.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    expected = LINE + "\n"
    if written != expected:
        print(
            f"error: post-write verification failed for {path}: "
            f"file content does not match the expected entry line "
            f"(got {len(written)} chars, expected {len(expected)})",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
