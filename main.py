#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-199 characters, not only white space, one line.
"""
import os
import sys

LINE = (
    "Restart required to install an update that moves one icon two pixels. "
    "Save your work, close your 40 tabs, and say goodbye to the PDF "
    "open since March — we picked this moment on purpose."
)


def main() -> int:
    if not (1 <= len(LINE) <= 199) or not LINE.strip() or "\n" in LINE:
        print(f"gate fail: {len(LINE)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
