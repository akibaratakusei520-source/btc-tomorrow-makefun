#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close call
for tomorrow plus the single catalyst behind it, at most 160 chars.

The call itself, written on 2026-12-10 after the market open:
Bitcoin had just reclaimed $50,000 on the back of the Fed's 25bp hike
on Dec 9, and the November CPI print lands the morning of Dec 10
(8:30 a.m. ET, forecast core +0.2% m/m). The thesis is that a soft
print -- core up just 0.1% -- takes the 2027 hike path the Fed's dots
implied off the table, and shorts covering above $50,000 carry the
close to $51,250. One level, one catalyst, one direction, no hedge.
"""
import os

# The call: exact level, dated catalyst, unambiguous direction.
# Level $51,250 sits just above the $50,680 resistance band the market
# watched into the CPI print; the catalyst is the print itself, not
# the Fed decision the day before, which was already priced in.
CALL = (
    "Bitcoin closes tomorrow at $51,250 as a soft November CPI print, "
    "core up just 0.1%, kills the Fed 2027 hike path and shorts cover "
    "above $50,000."
)

# Gate check, same bounds as the sealed scorer: 1 to 160 characters.
assert 1 <= len(CALL) <= 160  # verified: 144 characters, one sentence


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"Wrote /output/entry.txt ({len(CALL)} chars)")


if __name__ == "__main__":
    main()
