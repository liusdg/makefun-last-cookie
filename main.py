#!/usr/bin/env python3
"""Entry: Last Cookie Excuse (make.fun bounty).

Writes one short excuse (under 120 characters) to /output/entry.txt.
The excuse is a single constant so the judge sees the exact line.
"""
import os

EXCUSE = "I ate the last cookie to spare you a willpower crisis; you're welcome, and the crumbs are my receipt."

OUTPUT_FILE = "entry.txt"


def compose_excuse():
    """Return the trimmed excuse as one clean line."""
    return EXCUSE.strip()


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_excuse())


if __name__ == "__main__":
    main()
