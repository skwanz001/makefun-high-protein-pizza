"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch (1-600 chars) to /output/entry.txt.
Standard library only: the grading sandbox installs nothing.
"""

import os

PITCH = (
    "One kilo. One pan. A hundred and fifty grams of protein - and it still "
    "tastes like pizza night.\n"
    "\n"
    "Knead 300g flour with 250g Greek yoghurt and one egg: no yeast, no "
    "waiting, a chewy crust that does the heavy lifting. Spread 120g tomato "
    "passata, scatter 150g low-fat mozzarella, then 200g shredded chicken "
    "and oregano. Twenty minutes in a home oven at 220C: cheese blisters, "
    "edges go golden, chicken stays juicy.\n"
    "\n"
    "A whole kilo of pizza, about 150g of protein - roughly 19g a slice - "
    "from stuff in your fridge. No protein powder, no sad diet food. "
    "Bake it tonight: the pizza that lifts back."
)


def main() -> None:
    text = PITCH.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"pitch is {len(text)} chars, must be 1-600")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
