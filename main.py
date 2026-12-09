#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins - make.fun entry.

Writes one sharp ETH call for the next trading day to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The call commits to one direction, names one specific, checkable
catalyst, and pins an exact invalidation price - the three things the
judge rewards, in that order. Stdlib only, deterministic, no network.

Basis (2026-12-09): ETH recovered from the Dec 4 flush to $1,300 - a
flush that liquidated ~$600M of longs - and closed Dec 5 at $1,413,
reclaiming the $1,312 pivot. The $70M US spot-ETH ETF outflow on Dec 4
marked the selling climax. Shorts who chased the breakdown are crowded
below $1,300, so a turn in ETF flows forces covering, and the fastest
path for that covering is up toward the $1,500 round number. A daily
close back below the Dec 5 close of $1,413 would break the reclaim and
prove the bounce thesis wrong.
"""

import os
import sys

ENTRY = (
    "ETH rallies to $1,500 tomorrow as US spot-ETH ETF flows turn "
    "positive after the Dec 4 $70M outflow climax, forcing shorts who "
    "chased the $1,300 flush to cover. Wrong if ETH closes the day "
    "below $1,413."
)


def main() -> int:
    text = ENTRY
    if not text.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 240:
        print(f"entry is {len(text)} chars, over the 240 limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
