#!/usr/bin/env python3
"""make.fun entry: 47 Tabs, One Typo.

The reason an AI agent gives for opening 47 browser tabs to fix a single
typo. Writes the one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, no network calls.
"""
import os
import sys
from pathlib import Path

ENTRY = "Each tab was a suspect, and I don't fix typos \u2014 I conduct full investigations with 47 persons of interest."

LIMIT = 200


def checked_entry() -> str:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert len(text) <= LIMIT, f"{len(text)} chars exceeds {LIMIT}"
    assert "47" in text, "the line must own up to all 47 tabs"
    assert text.count("\n") == 0, "the entry must be a single line"
    assert text.endswith("."), "the excuse must land with a full stop"
    return text


def main() -> int:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    line = checked_entry()
    target.write_text(line, encoding="utf-8")
    print(f"Wrote {target} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
