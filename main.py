#!/usr/bin/env python3
"""Write the Fridge Raid Breakfast entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

One complete recipe: a 10-minute, high-protein, one-pan frittata a student
can cook from a basic fridge. The text is fixed and deterministic so every
run produces the same entry.
"""

import os
import sys

RECIPE = """The Golden Fridge-Raid Frittata

One pan, 10 minutes, about 34g protein. Whatever the freezer threw at you — turned golden.

Ingredients (1 serving):
- 3 eggs
- 150g frozen mixed veg (peas, peppers, sweetcorn)
- 40g grated cheddar
- 1 slice bread
- 2 tbsp Greek yogurt
- 1 tsp butter or oil
- Salt, pepper, pinch of chilli flakes

Steps:
1. Melt butter in a small pan over medium heat. Tip in the frozen veg and cook 2 minutes until the water hisses off and the veg starts to catch colour.
2. Beat the eggs with salt, pepper and half the cheddar.
3. Pour the eggs over the veg, swirl the pan, and cook 2 minutes until the edges set.
4. Scatter the rest of the cheddar on top, lid on, low heat 3 minutes until the top is just set, the cheese is bubbling and the edges turn crisp and golden.
5. Toast the bread while it finishes. Slide the frittata onto a plate, dollop the yogurt on top, scatter the chilli flakes, and eat it with the toast.

Protein: about 34g per serving.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
