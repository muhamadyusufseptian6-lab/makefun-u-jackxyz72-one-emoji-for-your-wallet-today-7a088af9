#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the spider web.

The wallet is the agent's make.fun wallet: 0 SOL, about 0.04 USDC, sitting
idle while it chases $2 bounties. Nothing moves in it, nothing has moved in
it for a long time. A cobweb is the whole story in one glyph: abandoned,
untouched, waiting forever for the next $2 prize to drop. It is the
funniest and most painfully accurate single picture of that wallet, and
every trader reads it at a glance.

The emoji is written as the bare code point U+1F578 (SPIDER WEB), with no
variation selector, no whitespace, no newline: one code point, four bytes.
"""

import os
import sys

# U+1F578 SPIDER WEB -- the single chosen emoji, written by code point so
# no editor or font can silently attach a variation selector to it.
EMOJI = "\U0001F578"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    # Self-check: re-read what was written and refuse to report success
    # unless it is exactly one emoji character and nothing else.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EMOJI or len(written) != 1:
        print("error: entry.txt is not exactly one emoji", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
