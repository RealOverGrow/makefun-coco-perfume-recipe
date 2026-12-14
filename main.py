#!/usr/bin/env python3
"""Sunday Scarf: a Coco Mademoiselle-inspired DIY perfume recipe.

Writes the recipe to /output/entry.txt (OUTPUT_DIR overrides the
directory for local testing). Nothing else is written anywhere.
"""
import os

ENTRY = """Sunday Scarf: Coco Mademoiselle-inspired 10 ml spray, 30 drops (15%)
You need: 10 ml spray bottle, funnel, pipette, 8 ml perfumer's alcohol (or 190-proof vodka), 0.5 ml distilled water, 2 drops glycerin.
1. Base first, like a warm scarf: patchouli 3, white musk 3, vanilla 2, vetiver 1 drop; swirl 10 seconds.
2. Heart: May rose 5, jasmine 3, lychee fragrance oil 3 drops; swirl again.
3. Top last so it stays bright: Sicilian orange 6, FCF bergamot 4 drops (FCF = no sun-sensitivity).
4. Add alcohol, water, glycerin; cap, shake 30 seconds. Rest 24-48 hours in a dark cupboard, shaking daily.
5. Patch-test first; keep from flame. Too earthy on day 2? Add 2 drops orange, rest 12 hours.
First spray: orange peel over rose; by evening, vanilla-musk still on your scarf."""


def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 800 characters,
    # not only white space. The trailing newline counts too.
    assert ENTRY.strip(), "entry is only white space"
    assert 1 <= len(ENTRY) + 1 <= 800, f"entry file is {len(ENTRY) + 1} chars, gate is 1-800"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
