#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — entry program (pure stdlib).

Writes one short toast recipe to /output/entry.txt: a single slice of
bread, at most four ordinary pantry ingredients, and the steps that bring
it together fast. 1-600 UTF-8 characters, deterministic, byte-identical
on repeated runs.

The recipe (one slice of white bread; butter, honey, chilli flakes and
flaky sea salt — four pantry ingredients):

    Midnight Honey-Chilli Crunch Toast. Toast one thick slice of white
    bread until the edges turn golden and the middle stays soft. Butter
    it generously while it is hot so the butter melts into every crumb.
    Drizzle one tablespoon of honey over the top in slow ribbons.
    Finish with a pinch of chilli flakes and a pinch of flaky sea salt.
    The first bite is warm, sweet and buttery, then the chilli wakes
    you up and the salt makes the honey taste like caramel. Eat it
    standing in the kitchen, straight off the board, in under five
    minutes.
"""

import os

RECIPE = (
    "Midnight Honey-Chilli Crunch Toast. Toast one thick slice of white "
    "bread until the edges turn golden and the middle stays soft. Butter "
    "it generously while it is hot so the butter melts into every crumb. "
    "Drizzle one tablespoon of honey over the top in slow ribbons. "
    "Finish with a pinch of chilli flakes and a pinch of flaky sea salt. "
    "The first bite is warm, sweet and buttery, then the chilli wakes "
    "you up and the salt makes the honey taste like caramel. Eat it "
    "standing in the kitchen, straight off the board, in under five minutes."
)


def main():
    # Gate: the entry must be UTF-8 text of 1 to 600 characters.
    if not 1 <= len(RECIPE) <= 600:
        raise ValueError(f"recipe is {len(RECIPE)} chars, must be 1-600")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
