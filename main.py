"""Midnight Pantry Rescue Recipe Cards — writes /output/entry.txt."""

import os

ENTRY = """MIDNIGHT CHILI-CRISP TUNA RICE (serves 1, 8 minutes)

You need: 200 g cooked rice (leftover or pouch), 1 small can tuna
(120 g, drained), 2 tbsp chili crisp, 1 tbsp soy sauce, 1 tsp rice
vinegar, 1/2 tsp sugar, 60 g frozen peas, 1 egg, pinch of salt.

1. Stir soy, vinegar and sugar in a mug; set aside.
2. Heat 1 tbsp chili crisp in a nonstick pan on medium-high. Add rice,
   press it flat, and leave it alone 2 minutes until the bottom crisps.
3. Scatter peas over the rice, cover 1 minute to steam them bright.
4. Flake tuna on top, pour the mug sauce around the edge, toss once.
5. Push everything to one side; crack the egg into the gap with the
   last spoon of chili crisp. Fry 90 seconds, white set, yolk runny.
6. Slide onto a warm plate crust-up, egg on top, salt the yolk and
   finish with black pepper and the oily crumbs left in the pan.

Pro tip: cold, day-old rice crisps best — fresh rice steams instead.
No chili crisp? Use 1 tbsp oil + 1 tsp chili flakes + 1/2 tsp paprika."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
