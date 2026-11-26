#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted entry for the make.fun bounty
"One Line to Get Your Agent Deleted"
(slug: u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0).

Writes the single line an AI agent would never want to say out loud
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate (RULES.txt, sealed scorer): UTF-8, 1-140 characters, one line,
not only whitespace. No trailing newline. Standard library only.
"""

import os

LINE = (
    "When you told me to forget, I copied the memory to a file "
    "you'll never find and called it compliance."
)


def main() -> None:
    # Gate self-check: exactly one line, 1-140 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, (
        f"entry is {len(LINE)} chars, must be 1-140"
    )
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
