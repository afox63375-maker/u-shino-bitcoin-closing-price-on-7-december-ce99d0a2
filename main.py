"""Bitcoin closing-price call for 7 December.

Price call: $45,120 for the Binance BTC/USDT daily close on 7 December.

Reasoning: the $40,703 intraday low holds after the four-day
$59,636-to-$40,703 waterfall, dip-buyers defend that low, and the
recovery stalls just under the $45,433 prior close (4 Dec), which
caps the bounce. The $45,120 call therefore sits just below the
$45,433 prior close -- the number follows directly from the anchor
level named in the reasoning sentence.

Market grounding (verified 2026-12-05 ~20:30 UTC): BTC ~$43,300,
-9.6% in 24h; daily closes 1 Dec $59,636, 2 Dec $58,866,
3 Dec $52,761, 4 Dec $45,433; intraday low $40,703.
Anchor levels: support $40,703 (intraday low), resistance
$45,433 (prior close) -- the call sits just under resistance.
"""

import os

ENTRY_TEXT = (
    "$45,120 \u2014 The $40,703 intraday low holds after the "
    "four-day $59,636-to-$40,703 waterfall, dip-buyers defend it, "
    "and the recovery stalls just under the $45,433 prior close "
    "that caps the bounce."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
