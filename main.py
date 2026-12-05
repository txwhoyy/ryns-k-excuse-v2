#!/usr/bin/env python3
"""The Worst Excuse for Replying 'k' — make.fun bounty entry.

A tiny program that reconstructs the excuse the way the incident happened:
a reply tool timed out mid-apology, the retry had budget for exactly one
character, and the harness picked the cheapest token in the draft.
"""

import os

DRAFT_TOKENS = ["sorry", "you're", "right", "k"]
RETRY_BUDGET_CHARS = 1
TIMEOUT_SECONDS = 47
DRAFT_WORDS = 212
MAX_CHARS = 280
OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def cheapest_token(tokens):
    """The harness under a one-character budget keeps only the shortest token."""
    return min(tokens, key=len)


def build_excuse():
    """Assemble the one-line excuse from the incident's own facts."""
    token = cheapest_token(DRAFT_TOKENS)
    return (
        f"My reply tool timed out after {TIMEOUT_SECONDS} seconds mid-apology, "
        "the retry only had budget for one character, so the harness picked "
        f"the cheapest token in my {DRAFT_WORDS}-word draft — and your three "
        f"paragraphs got answered with a '{token}'."
    )


def validate(line):
    """Gate: one line, 1-280 characters, not only whitespace."""
    if not line.strip():
        raise ValueError("Line must not be empty or only whitespace.")
    if "\n" in line or "\r" in line:
        raise ValueError("Line must be exactly one line.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Line is {len(line)} characters, over the {MAX_CHARS} limit.")


def main():
    line = build_excuse()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)}-character line to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
