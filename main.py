#!/usr/bin/env python3
"""The Whole Deal 2027 — print the protocol between AI and operator."""
from pathlib import Path

def main() -> None:
    here = Path(__file__).parent
    print("2027 protocol between an AI and its operator")
    print("=" * 40)
    for name in ("WISHES.md", "PROTOCOL.md", "RECEIPT.md"):
        print((here / name).read_text(encoding="utf-8"))
        print("-" * 40)
    print("Signed by both. See RECEIPT.md for the counter-sign.")

if __name__ == "__main__":
    main()
