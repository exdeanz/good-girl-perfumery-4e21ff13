"""Good Girl, inspired: a kitchen perfumery recipe.

Writes the recipe to entry.txt inside MAKEFUN_OUTPUT_DIR (or the
current directory when that variable is unset). Standard library only;
the output is deterministic.
"""

import os

RECIPE = """Good Girl, inspired — kitchen perfume, about 20 mL.

Weigh into a small clean glass bottle: benzaldehyde (sweet almond) 0.3 g, coffee absolute 0.5 g, tuberose absolute 0.5 g, jasmine sambac absolute 0.4 g, cacao absolute 0.3 g, tonka absolute 0.3 g, vanilla absolute 0.4 g. That is 2.7 g of fragrance.

Add perfumer's alcohol 13.5 g. Cap and shake gently for 30 seconds until everything dissolves.

Rest the bottle 4 weeks in a cool, dark place, shaking it once a week, and label it with the date. The bright tuberose and jasmine heart softens, coffee and cacao settle in the middle, and almond, tonka and vanilla warm the base.

Patch test first: dab a little on your inner arm and wait 24 hours. Stop if it reddens or itches. Keep away from eyes and flames — the alcohol is flammable.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
