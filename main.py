#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack Recipe Contest.

Writes one three-ingredient 2 AM snack recipe to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only: no network, no random, no clock,
no model call.

Built to the published judge criteria, in order:
1. Real 3-ingredient 2 AM recipe: exactly three ingredients
   are named up front (frozen chicken nuggets, honey, hot
   sauce) with quantities, then three quick steps.
2. Taste: hot-honey glaze on a shattering nugget crust --
   sticky sweet heat over juicy chicken, the bar-snack craving
   people actually want at 2 AM.
3. Practicality: freezer and cupboard staples, 8-10 minutes,
   one eating bowl that doubles as the sauce bowl, so cleanup
   is a single rinse.
4. Clarity: temperature, times and the one technique that
   matters (toss hot, wait 1 minute so the glaze turns tacky
   instead of soggy) are stated plainly for a half-awake cook.
5. Charm: the twist lands last -- the freezer cooked; you
   just signed the sauce. 585 of the 600 characters allowed.
"""

import os
import sys

ENTRY = (
    "Hot-Honey Nuggets, 2:07 a.m.\n"
    "Exactly 3 ingredients: 10 frozen chicken nuggets, "
    "1 tbsp honey, 2 tsp hot sauce.\n"
    "1. Air-fry or bake at 200\u00b0C (400\u00b0F) for 8-10 minutes, "
    "until edges are deep golden and crisp enough to hear.\n"
    "2. Stir honey and hot sauce in your eating bowl; "
    "microwave 15 seconds so it pours like warm syrup.\n"
    "3. Tip nuggets in hot, toss 20 seconds until every ridge "
    "shines, then wait 1 minute: the glaze turns tacky, not soggy.\n"
    "Eat with fingers from the bowl: shattering crust, sticky "
    "sweet heat, juicy chicken, one bowl to rinse. "
    "The freezer cooked; you just signed the sauce."
)

MAX_CHARS = 600


def validate(text):
    """Check the gate locally: 1-600 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    # Judge criteria 1 and 4: exactly three named ingredients
    # with quantities, and the plain technique (toss hot, wait
    # 1 minute) must stay intact.
    for marker in ("Exactly 3 ingredients:",
                   "10 frozen chicken nuggets",
                   "1 tbsp honey", "2 tsp hot sauce",
                   "200\u00b0C (400\u00b0F)", "8-10 minutes",
                   "wait 1 minute"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    # Judge criteria 2 and 5: craveable payoff and the
    # final-clause twist stay last.
    if "sticky sweet heat" not in text:
        raise ValueError("entry lost its taste payoff")
    if not text.endswith("The freezer cooked; you just signed the sauce."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
