"""Bitcoin Price Call: One Number, One Case.

Writes the forecast for BTC/USD at 21:00 WIB (14:00 UTC) on 5 December 2026
to <output>/entry.txt. The call was formed on 4 Dec 2026 from that day's
tape: BTC crashed from ~$59,600 to an intraday low of $50,093 on the US
government's quantum-safe encryption warning, bounced only to ~$53,500,
while $3.58bn of BTC flowed onto exchanges.
"""

import os

FORECAST = (
    "$49,750 by 21:00 WIB 5 Dec: the quantum-warning flush cut $59,600 to "
    "$50,093, the bounce stalled under $53,500, and $3.58bn of BTC hit "
    "exchanges \u2014 sellers still hold the tape. A daily close under $50,000 "
    "triggers stops to $49,750. Wrong if BTC reclaims $53,065."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORECAST.strip()
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read what landed on disk so a silent write failure cannot pass.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt on disk differs from the forecast"


if __name__ == "__main__":
    main()
