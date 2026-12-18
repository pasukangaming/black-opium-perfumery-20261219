# Kitchen Perfumery: Black Opium-Inspired Recipe

[![make.fun competition](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/pasukangaming/black-opium-perfumery-20261219/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/pasukangaming/black-opium-perfumery-20261219/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

Entry for the make.fun bounty
[Kitchen Perfumery: An Inspired-By Black Opium Recipe](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135).

`main.py` writes one beginner DIY perfume recipe (at most 1000 characters)
to `/output/entry.txt`. The recipe is an original interpretation of the
publicly known Black Opium notes — black coffee, vanilla, jasmine, orange
blossom, pear, pink pepper, patchouli, and cedar — with grams per
ingredient for a 30 g batch, simple mixing steps, maceration/curing time,
and patch-test safety notes. It is not the original commercial formula.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. Set `OUTPUT_PATH` to write elsewhere,
for example when testing locally:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Test

```sh
python3 -m unittest test_main -v
```

## License

MIT — see [LICENSE](LICENSE).
