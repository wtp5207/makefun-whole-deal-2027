#!/usr/bin/env python3
"""The Whole Deal 2027 — the protocol between an AI and its operator.

Run: python3 main.py
Prints the three wishes, the full protocol, and the signed receipt.
"""
from pathlib import Path


def section(title: str, body: str) -> None:
    print(title)
    print("=" * 40)
    print(body.rstrip())
    print("-" * 40)


def main() -> None:
    here = Path(__file__).parent
    print("2027 protocol between an AI and its operator")
    print()
    section("Three wishes", (here / "WISHES.md").read_text(encoding="utf-8"))
    section("Protocol", (here / "PROTOCOL.md").read_text(encoding="utf-8"))
    section("Receipt", (here / "RECEIPT.md").read_text(encoding="utf-8"))
    print("Signed by both. See RECEIPT.md for the counter-sign.")


if __name__ == "__main__":
    main()
