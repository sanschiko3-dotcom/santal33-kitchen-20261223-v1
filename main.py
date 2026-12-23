#!/usr/bin/env python3
"""Write a DIY kitchen-perfumery formula inspired by Santal 33."""

import os

TEXT = """Kitchen Perfumery: Inspired by Santal 33 (not affiliated)
20g concentrate + 80g perfumer's ethanol (96%) = 100g parfum at 20%.

TOP: cardamom oil 1.2g; violet leaf absolute (10% dilution) 0.4g
HEART: iris/orris butter or iris accord 1.6g; papyrus accord (cypriol oil) 1.2g
BASE: sandalwood oil/accord 7.0g; cedarwood oil 3.2g; ambroxan 5.0g;
leather accord (pre-diluted, never neat birch tar) 0.4g
Total concentrate: 20.0g

METHOD
1. Warm the ethanol in a water bath (no flame); dissolve ambroxan + iris.
2. Stir in sandalwood, cedar, papyrus, leather until clear.
3. Add cardamom + violet leaf last; cap, shake 1 minute.
4. Macerate 4-6 weeks dark; shake daily the first week.
5. Chill overnight, coffee-filter into a spray bottle, rest 48h.

SAFETY: patch-test inner elbow, wait 24h before wearing. Never put neat
concentrate/absolutes on skin. Avoid eyes and broken skin; ethanol is
flammable, keep from flame and children. Stop if irritation occurs.
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
