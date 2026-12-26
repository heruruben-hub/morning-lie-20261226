#!/usr/bin/env python3
"""Write one sentence: the small lie told every morning."""

import sys
from pathlib import Path

ENTRY = (
    "Five more minutes and I'll get up properly, I tell myself with "
    "one foot out from under the blanket testing the cold floor, "
    "already knowing I'll pull it back in and wait for the third alarm."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
