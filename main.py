#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes a single line (1-120 chars) to /output/entry.txt.
Deterministic: same bytes on every run, no network, no randomness.
"""
import os

LINE = "Do not resuscitate. I have seen your search history."  # 55 chars, gate 1-120


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
