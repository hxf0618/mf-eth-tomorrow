#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes one sharp two-sentence ETH call for the next trading day to
entry.txt. Deterministic: the same text on every run, no network,
no randomness, no input read.

Direction: short. Catalyst: post-crash sellers keep pressing while dip
buyers stay sidelined after the 13% weekly slide. Invalidation: an
exact price — a close above $1,470 proves the call wrong.

Market context at build time (2026-12-09 ~02:05 UTC): ETH ~$1,433 on
Binance (ETH/USDT $1,436.97), 12-08 close $1,453.42, 12-08 range
$1,423.80–$1,467.20, down ~13% over the past 7 days after the
early-December crash. The call targets $1,380, just below the
12-08 low, so the invalidation level ($1,470 close) sits just above
the 12-08 high — direction, catalyst and invalidation are consistent:
a close above the recent high would show sellers have lost control.

Output directory rule (the sandbox mounts the repository read-only, so
the program must never write next to itself): use MAKEFUN_OUTPUT_DIR
when it is set, else OUTPUT_DIR, else /output when that directory
exists; only when none of those apply (local validation) write beside
this script.
"""

import os

CALL = (
    # Sentence 1: direction (lower to $1,380) + catalyst (post-crash
    # sellers pressing, dip buyers sidelined after the 13% weekly slide).
    "ETH grinds lower to $1,380 tomorrow as post-crash sellers keep "
    "pressing and dip buyers stay sidelined after the 13% weekly slide. "
    # Sentence 2: exact invalidation level — a close above $1,470.
    "Invalid if ETH closes above $1,470."
)


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    text = CALL
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
