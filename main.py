#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one single-line call on where Bitcoin goes next after falling
below $46,000 to $43,798, down 13% in a day and 19% in a week.

The call: Bitcoin holds $43,000, grinds back to $46,000 by Sunday
as the weekly flush washes out leveraged longs.
"""

import os

LINE = "Bitcoin holds $43,000, then grinds back to $46,000 by Sunday as the 19% weekly flush washes out leveraged longs."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
