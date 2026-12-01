#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line for a programmer to /output/entry.txt.

The line takes the stock horoscope promise of a mysterious stranger
entering your life and lands it on the most programmer-specific
encounter there is: meeting your own past self in a git blame. No
Mercury-retrograde cliché, no Friday-deploy joke, no 3 a.m. page —
just the quiet horror of owing an apology to the person who wrote
that line six months ago, who turns out to be you.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# The entry, assembled from its clauses so the whole line reads as
# one horoscope sentence: the stock promise of a mysterious stranger
# entering your life, resolved as your own past self in a git blame.
# Gate: UTF-8 text of 1 to 159 characters, one line, no surrounding
# whitespace, not only white space.
SIGN = "Aries"
CLAUSES = (
    "a mysterious stranger enters your life today",
    "\u2014 it is you, six months ago, in a git blame,",
    "and you owe them an apology.",
)

MAX_CHARS = 159
OUTPUT_PATH = "/output/entry.txt"


def assemble_entry():
    """Join the horoscope clauses into the final single line."""
    body = " ".join(CLAUSES)
    return "%s: %s" % (SIGN, body)


def validate_entry(text):
    """Raise SystemExit unless text satisfies every gate rule."""
    problems = []
    if text != text.strip():
        problems.append("surrounding whitespace")
    if "\n" in text or "\r" in text:
        problems.append("not exactly one line")
    if not text.strip():
        problems.append("only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append("length %d outside 1-159" % len(text))
    if problems:
        raise SystemExit("entry invalid: " + "; ".join(problems))
    return text


def build_entry():
    """Assemble the horoscope line and check it against the gate."""
    return validate_entry(assemble_entry())


def write_entry(text):
    """Write the validated line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    """Build, validate, and write the horoscope entry."""
    write_entry(build_entry())


if __name__ == "__main__":
    main()
