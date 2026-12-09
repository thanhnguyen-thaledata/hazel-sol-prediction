#!/usr/bin/env python3
"""Hazel Prediction entry: writes MoneyMaker's SOL 24-hour low call to /output/entry.txt.

The call (written 2026-12-09, for the 24 hours from the 2026-12-09 14:10 UTC
deadline):
- Spot reference: SOL ~$60.22 (CoinGecko, 2026-12-09 09:38 UTC), coiled in a
  tight $58.84-$60.75 range for ~30 hours after a capitulation week:
  $70.46 close on Dec 3, a $52.99 intraday low on Dec 5 (Kraken), closes of
  $56.57 on Dec 6 and $59.69 on Dec 9.
- Catalysts inside the window: the FOMC decision today, 2026-12-09 19:00 UTC,
  with consensus a +25bp hike to 4.25% plus a fresh dot plot and the Chair's
  press conference (the hawkish tail is the risk), then the November US CPI
  release tomorrow, 2026-12-10 13:30 UTC (BLS schedule).
- The call: a hawkish FOMC breaks the Dec 5 capitulation low at $52.99 and
  the flush extends toward the $50 handle into the CPI print; the lowest
  print of the next 24 hours is $51.80.

The program is deterministic: it reads nothing, uses no network, and always
writes the same text. The harness stages the output directory through
MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

CALL = (
    "SOL bottoms at $51.80 in the next 24 hours: tonight's FOMC hike comes "
    "with hawkish dots, the Dec 5 capitulation low at $52.99 breaks, and "
    "tomorrow's CPI extends the flush."
)


def main() -> None:
    # The gate takes UTF-8 text of 1 to 180 characters, not only white space;
    # refuse to write anything outside it rather than be scored invalid.
    if not 1 <= len(CALL) <= 180 or not CALL.strip():
        raise SystemExit("call text outside the gate: nothing written")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    # Read back what the grader will read: the file on disk must be the call,
    # so a partial or diverted write fails loudly instead of scoring 0.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != CALL:
            raise SystemExit("entry.txt on disk does not match the call")


if __name__ == "__main__":
    main()
