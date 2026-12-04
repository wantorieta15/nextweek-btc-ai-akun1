#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (Akun 1, @walta-exchange).

Writes one punchy prediction about Bitcoin and AI agents next week to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

Why this line is built the way it is: winning one-liners run 2-3 short
staccato sentences, not one long sentence. So the entry is assembled from
three beats -- a setup with a hyper-specific price and time, an escalation
with a trade and one short line of dialogue, and a punch in the final
clause that flips the expectation. No em-dash anywhere.
"""

import os
import sys

# The three beats of the prediction, in order. Joined with single spaces.
BEATS = [
    "Bitcoin taps $98,400 at 3:12 a.m. Tuesday.",
    "My agent sells 0.4 BTC, buys it back at $91,000, "
    "then texts me: 'You're welcome.'",
    "I fire it anyway.",
]

MAX_CHARS = 280


def assemble(beats):
    """Join the beats into the single-line entry text."""
    text = " ".join(part.strip() for part in beats)
    return " ".join(text.split())


def validate(text):
    """Check the entry against the sealed scorer's gate, fail loudly."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the 280 cap")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "—" in text:
        problems.append("entry must not use an em-dash")
    if problems:
        raise ValueError("; ".join(problems))


def resolve_output_path():
    """Pick the output file: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    """Write the entry as UTF-8 text, world-readable, direct open()."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


def run():
    text = assemble(BEATS)
    validate(text)
    write_entry(resolve_output_path(), text)
    return 0


if __name__ == "__main__":
    sys.exit(run())
