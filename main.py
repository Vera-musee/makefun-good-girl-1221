"""A kitchen-perfumery take inspired by Good Girl.

Almond and coffee open it, tuberose and jasmine carry the middle,
and tonka, cacao and vanilla warm up the dry-down. This script
simply records the 30g recipe, safety notes included.
"""

import os
from pathlib import Path

RECIPE = (
    "Inspired-by Good Girl kitchen perfume, 30g batch (not the real perfume). "
    "Weigh into a clean glass bottle: jojoba oil 18g, almond 2.5g, coffee 2g, "
    "tuberose 3g, jasmine sambac 2.5g, tonka bean 1g, cacao 0.5g, vanilla 0.5g "
    "(use diluted fragrance oils/absolutes sold for skin). Add jojoba first, "
    "then each note, swirling gently after each; cap and label with date. "
    "Macerate 14 days in a dark cupboard, shaking once daily, then cure 7 more "
    "days before use. Patch-test a drop on the inner wrist and wait 24 hours; "
    "stop if irritated. Keep away from eyes, children and flames; do not ingest."
)


def bottle_recipe() -> Path:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    label = folder / "entry.txt"
    label.write_text(RECIPE + "\n", encoding="utf-8")
    return label


if __name__ == "__main__":
    print(bottle_recipe())
