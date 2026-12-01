#!/usr/bin/env python3
"""Useless Invention Pitch Tank entry.

Writes one deadpan one-line pitch for a completely useless everyday
invention to /output/entry.txt. Pure stdlib, no network, fully
deterministic: the same pitch every run.
"""

import os
import sys

PITCH = (
    "Investors, meet the StayDry: an umbrella that snaps itself shut "
    "the moment it starts raining, because it refuses to get wet on "
    "your behalf."
)


def main() -> int:
    if not 1 <= len(PITCH) <= 200:
        sys.stderr.write("pitch must be 1-200 characters, got %d\n" % len(PITCH))
        return 1
    out_dir = os.environ.get("OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
