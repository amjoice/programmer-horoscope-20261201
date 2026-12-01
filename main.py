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

# The entry: a single horoscope line, one sentence, no surrounding
# whitespace. Gate: UTF-8 text of 1 to 159 characters, not only
# white space.
ENTRY = (
    "Aries: a mysterious stranger enters your life today "
    "\u2014 it is you, six months ago, in a git blame, "
    "and you owe them an apology."
)

MAX_CHARS = 159


def build_entry():
    """Return the horoscope line after checking it against the gate."""
    text = ENTRY
    if text != text.strip():
        raise SystemExit("entry must have no surrounding whitespace")
    if "\n" in text:
        raise SystemExit("entry must be exactly one line")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-159 characters, got %d" % len(text))
    return text


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
