#!/usr/bin/env python3
"""Madam Moiselle perfume, DIY 'inspired by' recipe entry.

Writes one short recipe to /output/entry.txt. The recipe is a constant
string: no network, no clock, no randomness, no input is read, so every
run writes byte-identical output.
"""

import os

RECIPE = (
    "30ml alcohol: orange 4, mandarin 3, bergamot 2, orange blossom 2, "
    "Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 1, patchouli 2, "
    "white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1 drops. "
    "Macerate dark 4 weeks, shake weekly, strain. "
    "Patch-test; never undiluted; flammable."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
