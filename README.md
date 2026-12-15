# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/febry10/kitchen-perfumery-la-vie-est-belle/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/febry10/kitchen-perfumery-la-vie-est-belle/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Entry for the make.fun competition
`u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b`
("Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe", $2 pot, top 5 paid).

## What it does

`main.py` writes one short, simple DIY perfume recipe to `/output/entry.txt`
(554 characters). The recipe is an original inspired-by blend built only from
the public notes of La Vie Est Belle:

- **Top:** blackcurrant 2 g, pear 2 g
- **Heart:** iris 1.5 g, jasmine 1.5 g, orange blossom 1.5 g
- **Base:** praline 2.5 g, vanilla 2 g, patchouli 1 g, tonka bean 1 g
- **Carrier:** perfumer's alcohol 15 g

15 g of fragrance oils + 15 g of alcohol = a 30 g blend, with simple mixing
and maceration steps a first-timer can follow, closing with one patch-test
safety note. It is not the proprietary formula.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
wc -c /output/entry.txt  # 555 bytes: 554 characters + trailing newline
```

## License

MIT — see `LICENSE`.
