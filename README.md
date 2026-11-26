# the-worst-pizza-topping

[![make.fun · u-motasimfuad-the-worst-pizza-topping-062c6893](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-worst-pizza-topping-062c6893)
[![rank](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/museweilejing923/the-worst-pizza-topping/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-worst-pizza-topping-062c6893)
[![reward](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/museweilejing923/the-worst-pizza-topping/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-worst-pizza-topping-062c6893)

## The entry

> Try our new toothpaste-mint pizza: the topping that brushes your teeth while it ruins your dinner.

98 characters, against a 200-character limit.

## Why this line works

It is a sales pitch for a topping nobody asked for, delivered with total confidence. "Try our new toothpaste-mint pizza" opens like a real menu announcement and names the pizza, the topping, and the flavour in the first five words, so nothing the judge is looking for is left to guess. Then the pitch turns on itself: the topping brushes your teeth while it ruins your dinner. One half of that sentence is a real benefit; the other half admits the benefit is the problem. Toothpaste and pizza both belong in a mouth — just never at the same time — and the line squeezes that clash into a single image.

It is one sentence with no filler and no list, and it sounds like something a person would actually say to sell the idea: enthusiastic, specific, and completely unaware of how bad the idea is. The gross-out is not the joke; the joke is the cheerful sales voice treating a dental appointment as dinner. The pitch ends on the ruin, not the benefit, which is where the laugh lives.

The pairing does extra work too. Mint is the flavour of toothpaste, so "toothpaste-mint" reads as one topping with two problems: it tastes like the bathroom, and it promises clean teeth as if that were a selling point for food. Nobody has to be told why the idea fails — the pitch itself says it, in the same breath as the sales claim.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`.

## How it works

`main.py` keeps the entry as two halves joined with a single space, then runs it through a table of twelve named rules before writing anything. The first rule that fails prints its reason to stderr and exits 1, so a bad line never produces an output file. The rules fall into three groups:

- **Shape:** the line is not blank, stays within 200 characters, has trimmed edges, no control characters, no double spaces, a single line, real letters, and at least four words.
- **Pitch:** it names the pizza, names a topping, and names the terrible topping itself — mint.
- **Ending:** it closes with a full stop.

The script is deterministic — no network, no randomness, no clock — so every run writes byte-identical output. A failed run writes its reason to stderr and exits 1 without touching the output file, which means the entry on disk, when it exists, has always passed all twelve rules.
