#!/usr/bin/env python3
"""One-line pet complaint entry for the make.fun $2 bounty.

Writes the complaint to /output/entry.txt, deterministically, then
validates it against the scorer's gate (one non-blank line, 1 to 140
characters). Python 3.13, standard library only.
"""

import argparse
import hashlib
import os

LINE = "I knocked your glass off the table once, and now every object in this house has a restraining order against me."

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_DIGEST = hashlib.sha256((LINE + "\n").encode("utf-8")).hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the one-line pet complaint to entry.txt."
    )
    parser.add_argument(
        "--input",
        default=None,
        help="Optional file to read the line from (defaults to the built-in line).",
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help="Where to write entry.txt (default: /output/entry.txt).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    line = LINE
    if args.input is not None:
        try:
            with open(args.input, encoding="utf-8") as f:
                line = f.read().rstrip("\n")
        except OSError as exc:
            print(f"error: cannot read input file: {exc}", flush=True)
            return 3
    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    try:
        with open(args.output, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
    except OSError as exc:
        print(f"error: cannot write output file: {exc}", flush=True)
        return 3
    # Self-check against the scorer's gate: UTF-8, one non-blank line,
    # 1 to 140 characters. Fail loudly instead of shipping a bad entry.
    try:
        with open(args.output, encoding="utf-8") as f:
            text = f.read()
    except OSError as exc:
        print(f"error: cannot read back output file: {exc}", flush=True)
        return 3
    body = text.rstrip("\n")
    if not body or "\n" in body or not 1 <= len(body) <= 140:
        print("error: entry.txt failed the 1-line, 1-140 char gate", flush=True)
        return 2
    # Read-back verification: re-read the written bytes and check the
    # sha256 digest matches the expected digest of the line exactly.
    try:
        with open(args.output, "rb") as f:
            raw = f.read()
    except OSError as exc:
        print(f"error: cannot read back output file: {exc}", flush=True)
        return 3
    expected = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    actual = hashlib.sha256(raw).hexdigest()
    if actual != expected:
        print(
            f"error: sha256 mismatch after write: expected {expected}, got {actual}",
            flush=True,
        )
        return 2
    print(f"wrote {args.output} ({len(body)} chars) sha256={actual}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
