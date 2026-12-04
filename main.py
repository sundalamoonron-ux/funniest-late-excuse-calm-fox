#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Gate (RULES.txt): UTF-8 text, 1-199 characters,
not only whitespace, one sentence.
"""
import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 a pigeon stole my car keys, flew to the roof, "
    "and is holding them hostage until I pay a ransom in breadcrumbs."
)

GATE_MIN = 1
GATE_MAX = 199
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    length = len(EXCUSE)
    if not GATE_MIN <= length <= GATE_MAX:
        print(
            f"gate failed: excuse is {length} chars, must be "
            f"{GATE_MIN}-{GATE_MAX}",
            file=sys.stderr,
        )
        return 1
    if not EXCUSE.strip():
        print("gate failed: excuse is whitespace only", file=sys.stderr)
        return 1
    if EXCUSE.count(".") != 1 or not EXCUSE.endswith("."):
        print("gate failed: excuse must be exactly one sentence", file=sys.stderr)
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("gate failed: excuse must be a single line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE:
        print("read-back failed: entry.txt differs from the excuse", file=sys.stderr)
        return 1
    if "\n" in written:
        print("read-back failed: entry must be a single line", file=sys.stderr)
        return 1
    if not GATE_MIN <= len(written) <= GATE_MAX:
        print("read-back failed: entry outside the 1-199 gate", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
