# One Pan, One Perfect Omelette

[![make.fun](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/competitions/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/shusay12/makefun-u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/rank.svg)](https://make.fun/competitions/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/shusay12/makefun-u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/reward.svg)](https://make.fun/competitions/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for the [make.fun bounty "One Pan, One Perfect Omelette"](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) (ref=susay21) — one Python program that writes a complete omelette recipe as plain text: exact amounts for the eggs, fillings and extras, step-by-step cooking with times and heat, two variation ideas, and three tips for a fluffy, golden omelette that never turns rubbery.

## How it works

`main.py` (stdlib only, deterministic) writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT` when set). A `validate()` gate enforces the kit's gate before anything is written: UTF-8 text of 1–1000 characters, not only white space. The recipe is 966 characters / 983 bytes.

```sh
python3 main.py
```

Verified locally: the program was run three times; the last two runs produced byte-identical `entry.txt` (sha256 `fc7ec21dc77878c85f5ab7c81c4c0b1e5ed174fc48daebc315800f03eae5fb96`). The kit ships no local checker/grader — the server grades every entry — so the gate was verified directly against the kit's RULES.txt limits.
