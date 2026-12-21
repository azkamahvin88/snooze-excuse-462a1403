#!/usr/bin/env python3
"""Write the one-line snooze excuse to the entry file."""

import os
from pathlib import Path

ENTRY = "Shh, you sound tired too — let's snooze together for five more minutes."


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
