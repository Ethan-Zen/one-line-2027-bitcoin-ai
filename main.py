#!/usr/bin/env python3
"""Write one line: an honest, checkable prediction about Bitcoin and AI agents in 2027.

The make.fun "One Line for 2027: Bitcoin and AI" bounty grades /output/entry.txt,
so the program writes the line there (and echoes it to stdout so a local run can be
checked without the grader). Output is deterministic: no clock, no randomness, no
network.
"""

import os
import pathlib
import sys

LINE = (
    "Bitcoin's 2027 story is agents as plumbing, not price: I expect a top-10 pool "
    "to pay contractors in sats via agent-signed transactions, and agent-key losses "
    "under 1,000 BTC \u2014 float, not reserves."
)

OUT_DIR = pathlib.Path("/output")
LIMIT = 200


def render() -> str:
    """The one line, collapsed to single spaces so the gate counts what a reader sees."""
    return " ".join(LINE.split())


def validate(text: str) -> None:
    if not text.strip():
        raise SystemExit("the line is blank")
    if len(text) > LIMIT:
        raise SystemExit(f"the line is {len(text)} characters, over the {LIMIT} limit")


def write(text: str) -> pathlib.Path:
    """Write /output/entry.txt where the grader reads it; beside the program when absent."""
    try:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        target = OUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = pathlib.Path(__file__).resolve().parent / "entry.txt"
        target.write_text(text, encoding="utf-8")
    return target


def main(argv: list[str]) -> int:
    text = render()
    validate(text)
    if "--print-only" in argv:
        sys.stdout.write(text + "\n")
        return 0
    target = write(text)
    sys.stdout.write(text + "\n")
    sys.stderr.write(f"wrote {target} ({len(text)} chars)\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
