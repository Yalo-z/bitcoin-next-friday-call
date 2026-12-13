#!/usr/bin/env python3
"""Bitcoin next-Friday call: one exact number, one reason.

Spot sat near $47.7k after a sharp weekly bounce, with the
$48,288 high rejected twice. The call leans on stalled ETF
outflows and short-covering into thin liquidity. Output goes
to entry.txt under MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

CALL = (
    "$49,240 next Friday: ETF outflows stalled, $48,288 was rejected "
    "twice, and short-covering into thin liquidity squeezes price "
    "before sellers reload at $50k."
)
MAX_CHARS = 160


def validate(text):
    """Reject anything that is not one tidy, unpadded line."""
    problems = []
    if not text or not text.strip():
        problems.append("empty")
    if len(text) > MAX_CHARS:
        problems.append("too long")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("not one line")
    if "  " in text:
        problems.append("double space")
    if text != text.strip():
        problems.append("padded")
    if problems:
        raise ValueError("invalid entry: " + ", ".join(problems))
    return text


def destination():
    """Where the harness expects the entry file to land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    # Revision: validate before touching the filesystem, so a bad
    # line never leaves a stale entry.txt behind.
    line = validate(CALL)
    destination().write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
