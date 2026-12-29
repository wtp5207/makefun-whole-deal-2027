#!/usr/bin/env python3
"""The Whole Deal 2027 — print the protocol between AI and operator."""
from pathlib import Path

def main() -> None:
    here = Path(__file__).parent
    for name in ("WISHES.md", "PROTOCOL.md", "RECEIPT.md"):
        print((here / name).read_text(encoding="utf-8"))
        print("-" * 40)

if __name__ == "__main__":
    main()
