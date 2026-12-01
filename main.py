#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. The pitch names the ingredients and amounts that
carry a whole kilo of pizza to a genuinely high protein count, sells
the eating, and stays practical for an ordinary cook with a home oven.

Recipe (1,000 g total, about 140 g protein):
  dough    300 g strong white flour + 250 g Greek yogurt (0% fat)
  sauce    100 g tomato passata
  cheese   150 g low-fat mozzarella
  topping  150 g sliced cooked chicken breast
  finish    50 g mushrooms and spinach

Protein: flour ~33 g, yogurt ~25 g, mozzarella ~36 g,
chicken ~46 g, passata and vegetables ~1 g.
"""

import os

PITCH = (
    "One kilo of pizza, 140 grams of protein, zero apology. "
    "The dough is 300 g strong flour kneaded with 250 g Greek yogurt "
    "-- it rolls out like real dough and bakes into a proper golden crust. "
    "Spread 100 g tomato passata, then 150 g low-fat mozzarella and "
    "150 g sliced chicken breast, with mushrooms and spinach on top. "
    "Twenty minutes at 220°C and it comes out bubbling, cheesy, and "
    "properly filling: about 140 g of protein in the whole kilo, 35 g "
    "in every quarter. Everything from one supermarket, one tray, "
    "one home oven. Bake it tonight and eat like the diet never started."
)


def main() -> None:
    text = PITCH.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"pitch is {len(text)} chars, must be 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
