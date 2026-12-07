"""Christmas Day Bitcoin Call entry.

Writes a short, reasoned Bitcoin outlook to /output/entry.txt.
Standard library only; no network, no file reads outside this program.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, down 46% in 2026 after a flush: "
    "from $61,000 on 1 December to a $40,864 low on 5 December, with $1.8bn "
    "liquidated on 3 December. The trigger was a 2 December US quantum "
    "warning; the fuel was already there. US spot ETFs lost a record $6.2bn in "
    "November - 18 of 20 sessions negative, 84% from BlackRock's IBIT - and "
    "December added $840m in three sessions. Yet the flush is the stabiliser: "
    "forced sellers are spent - price bounced 15% off the low in 2 days - and "
    "Glassnode puts the average "
    "holder's cost (realised price) near $53,000, a level it revisits. The 9 December "
    "Fed decision is the swing. CALL: $52,000 on Christmas Day 2026, range "
    "$44,000-$60,000, confidence 55%. Wrong if: a weekly close below $41,000, or ETF "
    "outflows topping $1bn in a week."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
