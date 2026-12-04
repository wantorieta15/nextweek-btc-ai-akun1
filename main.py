#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (Akun 1, @walta-exchange).

Writes a single punchy prediction line about what Bitcoin and AI agents
do next week to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The line follows the winning one-liner shape: three short staccato
sentences, hyper-specific numbers (a price, a time, an amount), one short
line of dialogue, and the punch in the final clause.
"""

import os

ENTRY = (
    "Bitcoin taps $98,400 at 3:12 a.m. Tuesday. "
    "My agent sells 0.4 BTC, buys it back at $91,000, "
    "then texts me: 'You're welcome.' "
    "I fire it anyway."
)

MAX_CHARS = 280


def build_entry() -> str:
    """Return the prediction line, validated against the scorer's gate."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 280 cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path() -> str:
    """Resolve the output file from the environment, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = build_entry()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
