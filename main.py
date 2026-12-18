#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Angle: the fridge as a gatekeeper. It demands a password before it opens
at midnight, and the password is a promise about tomorrow morning that
both sides know is a lie -- yet the fridge accepts the lie as payment.
"""

import os

# Revision: the first draft explained the lie; this one lets the fridge
# price it instead -- fiction accepted as exact change is the payoff,
# and "lets me in" keeps the gatekeeper/bouncer beat in fewer words.
LINE = (
    "My fridge won't open at midnight without the password, so I say "
    "'gym at six' and it lets me in \u2014 we both know the lie, but "
    "apparently fiction counts as exact change."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
