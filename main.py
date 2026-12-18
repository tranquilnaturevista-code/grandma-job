#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — entry program.

This program does exactly one thing: it hands the grader a single
hand-written sentence that explains a modern job to a grandmother so
she both understands it and laughs. The sentence lives in this file,
is written to ``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``),
and is checked against the competition gate before anything is
written: one sentence, at most 25 words, 1-200 UTF-8 characters, a
single line, not blank. The text is fixed and never changes between
runs.

The job chosen is a pet-influencer manager: someone paid to run a
famous cat's online diary and negotiate its brand deals. It is a
genuinely modern job, but every word of the explanation is one a
grandma already owns — diary, biscuit, nap, meetings — so the job
clicks at once, and the laugh lands on the last beat: the cat naps
through its meetings and still out-earns the person doing the work.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. One sentence, plain
# words, an everyday image (a cat's diary, biscuit deals, a nap
# through meetings), and the punchline saved for the final clause:
# the employee who sleeps on the job earns more than the manager.
LINE = (
    "Grandma, I run a famous cat's online diary, negotiate his "
    "biscuit deals, and watch him nap through meetings earning "
    "more than me."
)

MIN_CHARS = 1
MAX_CHARS = 200
MAX_WORDS = 25


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    words = len(line.split())
    if words > MAX_WORDS:
        found.append(
            "line is %d words; the brief allows at most %d"
            % (words, MAX_WORDS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    # One sentence: a single sentence-ending mark, at the very end.
    if not line.endswith(".") or line.count(".") != 1:
        found.append("line must be exactly one sentence ending in '.'")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(LINE)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != LINE:
        print("gate: entry.txt on disk is not the line", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d words, %d characters, %d bytes"
        % (target, len(saved.split()), len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
