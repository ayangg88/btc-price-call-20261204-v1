"""Bitcoin Price Call: One Number, One Case.

Entry for the make.fun bounty
"Bitcoin Price Call: One Number, One Case"
(u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

The entry is a single BTC/USD price call for 21:00 WIB, 5 Dec 2026,
plus one line of reasoning, written to /output/entry.txt.
"""

import os

LINE = "BTC/USD $55,000 at 21:00 WIB, 5 Dec. The fall ran $59,280 to $52,367, a $6,913 drop; a 38% retracement lands at $55,000, and oversold buyers lift price there by the hour. Risk: if $52,367 is not the low, the retracement math is void and $50k is next."


def main():
    # Write exactly the call line, with no trailing newline, so the
    # entry stays a single line of at most 280 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
