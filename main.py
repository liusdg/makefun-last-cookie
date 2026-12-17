#!/usr/bin/env python3
"""Entry: Last Cookie Excuse (make.fun bounty).

Writes one short excuse (under 120 characters) to /output/entry.txt.
"""
import os

EXCUSE = "I ate the last cookie to spare you a willpower crisis; you're welcome, and the crumbs are my receipt."


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
