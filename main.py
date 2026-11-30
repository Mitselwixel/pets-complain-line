#!/usr/bin/env python3
"""One-line pet complaint entry for the make.fun $2 bounty.

Writes the complaint to /output/entry.txt, deterministically, then
validates it against the scorer's gate (one non-blank line, 1 to 140
characters). Python 3.13, standard library only.
"""

import os

LINE = "I knocked your glass off the table once, and now every object in this house has a restraining order against me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Self-check against the scorer's gate: UTF-8, one non-blank line,
    # 1 to 140 characters. Fail loudly instead of shipping a bad entry.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        text = f.read()
    body = text.rstrip("\n")
    if not body or "\n" in body or not 1 <= len(body) <= 140:
        raise SystemExit("entry.txt failed the 1-line, 1-140 char gate")
    print(f"wrote {OUTPUT_PATH} ({len(body)} chars)")


if __name__ == "__main__":
    main()
