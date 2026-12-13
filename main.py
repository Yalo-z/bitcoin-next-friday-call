#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (at most 160 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when that variable is not set.
"""

import os
from pathlib import Path

# Call check: one exact number, one checkable reason (flows + level).
LINE = '$49,240 next Friday: ETF outflows stalled, $48,288 was rejected twice, and short-covering into thin liquidity squeezes price before sellers reload at $50k.'


def check(line: str) -> str:
    """Guard the entry: one unpadded line of 1-160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if line != line.strip() or not line.strip():
        raise ValueError("entry must be unpadded and not only whitespace")
    return line


def main() -> None:
    line = check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
