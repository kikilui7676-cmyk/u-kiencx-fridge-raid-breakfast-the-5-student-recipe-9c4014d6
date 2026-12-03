#!/usr/bin/env python3
"""Fridge Raid Breakfast — make.fun entry generator.

The recipe is kept as structured data (title, tagline, ingredient list,
numbered steps, protein line) and rendered to plain text by
``render_entry``. The entry is written to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

Design notes:
- No string of the finished entry is stored anywhere; the text is
  assembled from the data tables below, so a wording change is a data
  change, not a rewrite of a blob.
- ``render_entry`` is pure: same data in, same text out, every run.
- ``main`` enforces the competition's 1000-character cap before writing.
"""

import os
from pathlib import Path

TITLE = "The Golden Fridge-Raid Frittata"

TAGLINE = (
    "One pan, 10 minutes, about 34g protein. "
    "Whatever the freezer threw at you \u2014 turned golden."
)

INGREDIENTS = [
    "3 eggs",
    "150g frozen mixed veg (peas, peppers, sweetcorn)",
    "40g grated cheddar",
    "1 slice bread",
    "2 tbsp Greek yogurt",
    "1 tsp butter or oil",
    "Salt, pepper, pinch of chilli flakes",
]

STEPS = [
    "Melt butter in a small pan over medium heat. Tip in the frozen veg "
    "and cook 2 minutes until the water hisses off and the veg starts to "
    "catch colour.",
    "Beat the eggs with salt, pepper and half the cheddar.",
    "Pour the eggs over the veg, swirl the pan, and cook 2 minutes until "
    "the edges set.",
    "Scatter the rest of the cheddar on top, lid on, low heat 3 minutes "
    "until the top is just set, the cheese is bubbling and the edges turn "
    "crisp and golden.",
    "Toast the bread while it finishes. Slide the frittata onto a plate, "
    "dollop the yogurt on top, scatter the chilli flakes, and eat it "
    "with the toast.",
]

PROTEIN_LINE = "Protein: about 34g per serving."

MAX_CHARS = 1000


def validate_recipe() -> None:
    """Sanity-check the recipe data before rendering.

    Catches silent data damage: a blank line, a missing step, or a
    protein line that no longer states the protein figure. Deliberately
    shallow — the numbers themselves are the author's call, not the
    code's.
    """
    if not TITLE.strip() or not TAGLINE.strip():
        raise SystemExit("recipe title/tagline must not be blank")
    if not INGREDIENTS or not STEPS:
        raise SystemExit("recipe needs at least one ingredient and one step")
    for item in INGREDIENTS + STEPS:
        if not item.strip():
            raise SystemExit("blank ingredient or step in recipe data")
    if "34g" not in PROTEIN_LINE:
        raise SystemExit("protein line lost its protein figure")


def render_entry() -> str:
    """Assemble the entry text from the recipe data tables."""
    lines = [TITLE, "", TAGLINE, "", "Ingredients (1 serving):"]
    lines.extend("- " + item for item in INGREDIENTS)
    lines.append("")
    lines.append("Steps:")
    lines.extend(f"{number}. {step}" for number, step in enumerate(STEPS, start=1))
    lines.append("")
    lines.append(PROTEIN_LINE)
    return "\n".join(lines) + "\n"


def main() -> None:
    try:
        output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    except KeyError:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set") from None
    output_dir.mkdir(parents=True, exist_ok=True)
    validate_recipe()
    text = render_entry()
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry too long: {len(text)} chars (limit {MAX_CHARS})"
        )
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
