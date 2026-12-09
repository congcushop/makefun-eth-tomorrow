#!/usr/bin/env python3
"""Entry for make.fun bounty: ETH Tomorrow: Sharpest Price Call Wins"""
import os

TEXT = "Long into 10 December: ETH squeezes to $1,490 as shorts crowded under $1,467 cover into the Fed decision; invalidated by a daily close below $1,420."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
