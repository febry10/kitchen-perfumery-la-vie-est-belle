"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Writes one short, simple DIY perfume recipe to /output/entry.txt.
The recipe is an original inspired-by blend built only from the public
notes of La Vie Est Belle (blackcurrant + pear top; iris, jasmine and
orange blossom heart; praline, vanilla, patchouli and tonka bean base).
Every ingredient is given in grams: 15 g of fragrance oils plus 15 g
of perfumer's alcohol, 30 g in total.
"""

import os

RECIPE = """La Vie Est Belle \u2014 Inspired Kitchen Perfume (30 g)

Top: blackcurrant 2 g, pear 2 g.
Heart: iris 1.5 g, jasmine 1.5 g, orange blossom 1.5 g.
Base: praline 2.5 g, vanilla 2 g, patchouli 1 g, tonka bean 1 g.
Perfumer's alcohol 15 g.

1. Weigh the base notes into a small glass bottle, then the heart, then the top.
2. Pour in the alcohol, cap tightly, and shake gently for 30 seconds.
3. Macerate in a cool, dark place for 2 weeks, shaking once a day, then strain and bottle.

Patch test: dab one drop on your inner arm and wait 24 hours before wearing it."""

# The gate requires 1 to 800 characters of UTF-8 text.
assert 1 <= len(RECIPE) <= 800, "recipe must be 1-800 characters, got %d" % len(RECIPE)

# Every ingredient must be given in grams, and the amounts must add up
# to a blend a beginner can actually mix: 15 g oils + 15 g alcohol = 30 g.
OILS_G = [2, 2, 1.5, 1.5, 1.5, 2.5, 2, 1, 1]
assert sum(OILS_G) == 15, "fragrance oils must total 15 g"
assert sum(OILS_G) + 15 == 30, "blend must total 30 g"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print("wrote /output/entry.txt (%d characters)" % len(RECIPE))


if __name__ == "__main__":
    main()
