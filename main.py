"""Write one short inspired-by perfume recipe to /output/entry.txt."""

import os

RECIPE = """Inspired by La Vie Est Belle: kitchen perfume, 30.00 g (original blend)
Use cosmetic-grade perfume accords; weigh on a 0.01 g scale.
Base: praline 0.90 g, vanilla 0.70 g, tonka bean 0.45 g, patchouli 0.30 g.
Heart: iris 0.60 g, jasmine 0.55 g, orange blossom 0.45 g.
Top: blackcurrant 0.30 g, pear 0.25 g.
Perfumer's alcohol 25.50 g. Total 30.00 g (15% scent).
Mix base, heart, then top in a clean glass bottle; swirl 1 minute. Add alcohol, cap, shake gently.
Macerate sealed in the dark 14 days, shaking daily for 7 days, then rest 2 days. Filter if cloudy into a spray bottle.
Patch test on the inner elbow for 24 hours; stop if redness, itching or burning appears. Avoid eyes/broken skin, obey suppliers' usage limits, keep from flames.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(RECIPE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(RECIPE)


if __name__ == "__main__":
    main()
