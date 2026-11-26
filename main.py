#!/usr/bin/env python3
"""Write the one-line gadget roast to /output/entry.txt."""

import os
from pathlib import Path

# One line, at most 200 characters: the tool meant to remember everything
# fails at the one thing it was asked to remember.
LINE = "My password manager locked me out because I couldn't remember the password it generated for the password manager."

OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
