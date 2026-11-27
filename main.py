#!/usr/bin/env python3
"""Entry program for make.fun contest "One Word From Your Ex".

Writes the entry text to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text of 1 to 24 characters, single line, not only whitespace.
No trailing newline is written.

Why this line fits the brief: the contest asks for the one word your ex
would send. "Who-dis?" is that reply — eight characters that say
everything: they deleted your number, you are a stranger now, and the
conversation is over before it starts. One hyphenated word, maximum sting.
"""

import os

ENTRY_TEXT = "Who-dis?"


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 24, "entry must be 1-24 characters"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be a single line"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
