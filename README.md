# Sell Ice to a Penguin in One Line

[![make.fun](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/aurorabelle788/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624-v1/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/aurorabelle788/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624-v1/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

Entry for the [make.fun bounty "Sell Ice to a Penguin in One Line"](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624): a one-line writing contest selling ice to a penguin in at most 199 characters. A judge model rewards the funniest, most convincing and most original pitch.

## The line

> Sir, the ice under your feet is free — this cube is hand-chipped, single-origin, and personally insulted by a walrus, so the whole rookery will want your supplier's number.

Why it works: the setup names the absurdity head-on (a penguin already stands on free ice), then the turn reframes this one cube as a luxury good — hand-chipped, single-origin, and personally insulted by a walrus — so the sale is not about cold at all but about status. The payoff lands on envy: the rookery wanting the penguin's supplier's number is the reason to buy. It sidesteps the snow, cold and fish jokes entirely and leans on artisanal-coffee parody instead.

## How it works

`main.py` is a small, deterministic, stdlib-only Python program. It writes the single pitch line to `/output/entry.txt` at runtime — no network, no pre-placed artifact, no dependencies.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
