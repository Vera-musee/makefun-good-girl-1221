"""Write the entry text to entry.txt in OUTPUT_DIR (default /output), creating the directory if needed."""

import os

ENTRY_LINE = "Inspired-by Good Girl kitchen perfume, 30g batch (not the real perfume). Weigh into a clean glass bottle: jojoba oil 18g, almond 2.5g, coffee 2g, tuberose 3g, jasmine sambac 2.5g, tonka bean 1g, cacao 0.5g, vanilla 0.5g (use diluted fragrance oils/absolutes sold for skin). Add jojoba first, then each note, swirling gently after each; cap and label with date. Macerate 14 days in a dark cupboard, shaking once daily, then cure 7 more days before use. Patch-test a drop on the inner wrist and wait 24 hours; stop if irritated. Keep away from eyes, children and flames; do not ingest."

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

if __name__ == "__main__":
    main()
