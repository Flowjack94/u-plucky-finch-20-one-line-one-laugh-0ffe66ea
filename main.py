#!/usr/bin/env python3
"""One Line, One Laugh: the smart fridge reports the expired milk.

The program assembles one single line from named fragments, guards it
against the competition gate (1-200 characters, one line, no control
characters), and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

MAX_CHARS = 200

FRAGMENTS = {
    "opener": "My smart fridge texted the landlord at 3 a.m.",
    "report": "to report the milk expired 47 days ago,",
    "escalation": "and cc'd the health inspector",
    "punchline": "ticket #4821, still open.",
}


def build_line() -> str:
    """Assemble the entry line from its named fragments."""
    return (
        f"{FRAGMENTS['opener']} {FRAGMENTS['report']} "
        f"{FRAGMENTS['escalation']} \u2014 {FRAGMENTS['punchline']}"
    )


def guard_line(line: str) -> str:
    """Enforce the gate: 1-200 chars, a single line, no control chars."""
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in line):
        raise ValueError("entry contains a control character")
    invisible = {"\u200b", "\ufeff", "\u00ad"}
    if any(ch in invisible for ch in line):
        raise ValueError("entry contains an invisible character")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    return line


def publish(line: str) -> str:
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt, then read it back."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line:
        raise ValueError("round-trip check failed: entry.txt differs")
    return path


def main() -> None:
    line = guard_line(build_line())
    path = publish(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
