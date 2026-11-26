#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — entry program.

Writes one line: the error message an AI agent shows when it runs out
of tokens mid-sentence.
"""

import os
import stat

ENTRY_TEXT = (
    "Error: token budget exhausted \u2014 9,847 of 9,847 spent, "
    "the last one on the word 'however'."
)


def main() -> None:
    # Gate: 1-140 characters, a single line, not only whitespace.
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
