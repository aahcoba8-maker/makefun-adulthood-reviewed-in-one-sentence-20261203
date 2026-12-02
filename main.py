"""make.fun entry — Adulthood, Reviewed in One Sentence (v2).

Writes a single one-sentence product review of being an adult to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (falling back to this script's own
directory when the variable is unset). Stdlib only, no network.
"""

import os
import sys

ENTRY = "One star: my paycheck arrives, waves hello, then leaves to pay the bills."

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> int:
    if not ENTRY or ENTRY.strip() == "":
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print("error: entry must be 1-160 characters", file=sys.stderr)
        return 1
    if len(ENTRY.split()) > MAX_WORDS:
        print("error: entry must be at most 25 words", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("error: entry must not have leading or trailing whitespace",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            print("error: written entry does not match", file=sys.stderr)
            return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
