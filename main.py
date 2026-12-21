"""Good Girl, inspired: a kitchen perfumery recipe (part-2 revision).

Builds the recipe from a materials table and writes it to entry.txt
inside MAKEFUN_OUTPUT_DIR (or the current directory when that variable
is unset). Standard library only; the output is deterministic, the same
recipe bytes on every run.
"""

import os

# Fragrance materials: (display name, grams). Only the seven public Good
# Girl notes: almond, coffee, tuberose, jasmine sambac, tonka bean,
# cacao, vanilla. Every amount is a 0.1 g step a kitchen scale can weigh.
MATERIALS = [
    ("benzaldehyde (sweet almond)", 0.3),
    ("coffee absolute", 0.5),
    ("tuberose absolute", 0.5),
    ("jasmine sambac absolute", 0.4),
    ("cacao absolute", 0.3),
    ("tonka absolute", 0.3),
    ("vanilla absolute", 0.4),
]

ALCOHOL_GRAMS = 13.5
CURE_WEEKS = 4


def _weigh_paragraph() -> str:
    """The weighing step, with a handling tip for thick absolutes first.

    Six of the seven materials are absolutes, which are thick and sticky
    and often near-solid at room temperature; a beginner needs the warm
    water tip before weighing, or the recipe stalls at step one.
    """
    listed = ", ".join(f"{name} {grams:.1f} g" for name, grams in MATERIALS)
    total = sum(grams for _, grams in MATERIALS)
    return (
        "If an absolute is too thick to pour, stand its jar in warm, not "
        "hot, water for a minute first. Weigh into a small clean glass bottle: "
        f"{listed}. That is {total:.1f} g of fragrance."
    )


def build_recipe() -> str:
    """Assemble the recipe paragraphs in the order a beginner follows."""
    paragraphs = [
        "Good Girl, inspired — kitchen perfume, about 20 mL.",
        _weigh_paragraph(),
        "Add perfumer's alcohol "
        f"{ALCOHOL_GRAMS:.1f} g. Cap and shake gently for 30 seconds until "
        "everything dissolves.",
        f"Rest the bottle {CURE_WEEKS} weeks in a cool, dark place, shaking "
        "it once a week, and label it with the date. The bright tuberose "
        "and jasmine heart softens, coffee and cacao settle in the middle, "
        "and almond, tonka and vanilla warm the base.",
        "Patch test first: dab a little on your inner arm and wait 24 "
        "hours. Stop if it reddens or itches. Keep away from eyes and "
        "flames — the alcohol is flammable.",
    ]
    return "\n\n".join(paragraphs) + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_recipe())


if __name__ == "__main__":
    main()
