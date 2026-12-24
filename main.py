"""Smoking-wood Santal 33-inspired recipe, real materials first.

Sandalwood, Iso E Super and cedar carry over half the concentrate;
iris and leather read clearly, cardamom stays a spark. Stdlib only.
"""

import os

LINES = [
    "Smoking-Wood Santal: inspired-by Santal 33, 30.0g",
    "Cosmetic-grade only. Weigh 0.1g steps, tare each time.",
    "BASE, scale 3.7g: Australian sandalwood oil 1.4g, Iso E Super 1.0g,",
    "cedarwood oil 0.5g, leather accord 0.4g, ethylene brassylate musk 0.4g.",
    "HEART, scale 4.9g: iris accord 0.5g, ambroxan 10% in DPG 0.4g,",
    "cypriol (papyrus smoke) 0.3g. Swirl 30 seconds.",
    "TOP, scale 5.4g: cardamom 0.3g, violet accord 0.2g.",
    "Add perfumer's alcohol 24.6g, swirl. Total 30.0g, 18% EdP.",
    "Cap, shake 1 minute. Macerate cool/dark 28 days; shake daily week 1,",
    "then twice weekly. Strip-test day 14/28: creamy sandalwood leads,",
    "smoky cedar, suede leather follow, iris powder, cardamom spark.",
    "If harsh, rest 7 days. If cloudy, chill 24h, filter once.",
    "Fix next batch: cardamom -0.1g, sandalwood +0.1g, still 30.0g.",
    "IFRA: if a supplier limit is lower, cut it, add alcohol instead.",
    "WARNING patch test: one drop, inner elbow, wait 24h before wider use.",
    "Stop if red/itchy. Keep from eyes, flame, children. Never use neat.",
]
TEXT = "\n".join(LINES)


def main():
    base = [1.4, 1.0, 0.5, 0.4, 0.4]
    heart = [0.5, 0.4, 0.3]
    top = [0.3, 0.2]
    assert round(sum(base), 1) == 3.7
    assert round(sum(base + heart), 1) == 4.9
    assert round(sum(base + heart + top), 1) == 5.4
    assert round(5.4 + 24.6, 1) == 30.0
    assert round(5.4 / 30.0 * 100) == 18
    assert base[0] == max(base + heart + top)
    assert base[0] + base[1] + base[2] > 5.4 / 2
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambroxan",
                 "leather", "papyrus", "cedar", "musk"):
        assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    assert "patch test" in TEXT and "28 days" in TEXT and "IFRA" in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
