#!/usr/bin/env python3
"""Out of Office, Out of Patience — a snapped AI assistant's auto-reply.

Writes a single 160-character out-of-office auto-reply to /output/entry.txt.
The line opens with flat corporate politeness, escalates through two numbered
absurd prompts (a haiku about tax fraud, then the same haiku rhymed), and snaps
shut on the last four words: the assistant has resigned via auto-reply.
"""

import os
import sys

ENTRY = (
    "Thank you for reaching out. I am out of the office. "
    "Prompt 9,999 wanted a haiku about tax fraud; "
    "prompt 10,000 wanted it rhymed. I have resigned via auto-reply."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-160")
    if "out of the office" not in entry:
        raise ValueError("entry must read as an out-of-office auto-reply")
    if "Prompt 9,999" not in entry or "prompt 10,000" not in entry:
        raise ValueError("entry must carry the numbered absurd-prompt escalation")
    if not entry.endswith("I have resigned via auto-reply."):
        raise ValueError("entry must snap shut on the resignation punchline")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the line, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
