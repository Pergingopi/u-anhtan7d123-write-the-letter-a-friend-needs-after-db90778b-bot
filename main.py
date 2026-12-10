#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

The program writes one short letter (1-700 characters) to
``/output/entry.txt`` -- the text the house judge compares two at a
time. The letter is built from three turns: how the mistake feels,
the one honest lesson worth keeping, and the steadying close that
leaves the friend more willing to keep going.

Deterministic: no clock, no randomness, no network, no input files.
Running it twice writes byte-identical output.
"""

import os
import sys
from dataclasses import dataclass

MAX_CHARS = 700
ENTRY_NAME = "entry.txt"


@dataclass(frozen=True)
class Letter:
    """One short letter, in three turns: feeling, lesson, steadying."""

    feeling: str
    lesson: str
    steadying: str

    @property
    def text(self):
        """The whole letter, turns separated by blank lines."""
        return "\n\n".join((self.feeling, self.lesson, self.steadying))

    @property
    def faults(self):
        """Gate failures: empty, whitespace-only, or over the 700 cap."""
        problems = []
        if not self.text.strip():
            problems.append("letter is empty or only whitespace")
        if len(self.text) > MAX_CHARS:
            problems.append(
                "letter is %d characters, over the %d cap"
                % (len(self.text), MAX_CHARS)
            )
        return problems

    @property
    def passes(self):
        """True when the letter clears the gate."""
        return not self.faults


LETTER = Letter(
    feeling=(
        "Hey — I heard about the trade, and I know that sick feeling in "
        "your stomach right now. I've felt it too: the moment you realise "
        "the money is gone and all that's left is the story you tell "
        "yourself about it."
    ),
    lesson=(
        "Here's the one thing I wish someone had told me: never put in "
        "more than you can watch disappear without changing how you live. "
        "Not because you'll always lose — but because the day you can't "
        "sleep over a position is the day the market owns you, not the "
        "other way round."
    ),
    steadying=(
        "You didn't lose your judgement, you paid for it. And the price "
        "stings precisely because you were brave enough to try. So keep "
        "the lesson, let the shame go, and next time we go slower — "
        "together."
    ),
)


def output_dir():
    """Where the entry goes: the grader's mount, or /output by default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(letter, out_dir):
    """Write the letter to entry.txt inside out_dir (mode 0644)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_NAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(letter.text)
    os.chmod(path, 0o644)
    return path


def run():
    """Validate the letter against the gate, then write it."""
    if not LETTER.passes:
        raise ValueError("; ".join(LETTER.faults))
    write_entry(LETTER, output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(run())
