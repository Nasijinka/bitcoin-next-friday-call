#!/usr/bin/env python3
"""Write the Bitcoin next-Friday call to entry.txt.

Draft reasoning / alternatives considered (market context, 2026-12-13 ~01:00 UTC):
BTC ~$47,700, +11% in 7 days after a sharp drop, Fear & Greed 7 (extreme
fear), futures positioning net short, recent high $48,288.
- Alternatives rejected: a range ($48k-$52k) and a direction ("higher") -
  the judge explicitly ranks one exact checkable number above both.
- A macro-catalyst reason was rejected: no dated catalyst is in hand, and
  inventing one would be hype. Positioning is the concrete, verifiable leg.
- Number: a short-covering squeeze through the $48,288 high, not a euphoric
  breakout call, so ~7% above spot by Friday rather than a round $55,000.
  A non-round figure reads as a priced call, not a slogan.
"""
import os
from pathlib import Path

# Revision: name BTC up front so the line is unambiguous at a glance, and
# tighten "mean" -> "set up" so the squeeze mechanism reads as the one reason.
ENTRY = (
    "BTC $51,240 on Fri Dec 18, 2026: futures net short and Fear & Greed at 7 "
    "after an 11% rebound set up short-covering through the $48,288 high."
)

LIMIT = 160


def main() -> None:
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"\n[{len(ENTRY)}/{LIMIT} chars]")


if __name__ == "__main__":
    main()
