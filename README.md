# One-Sentence Moon Restaurant Review

[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/agitdut/moon-restaurant-review/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/agitdut/moon-restaurant-review/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) bounty on make.fun.

## What it does

`main.py` (Python 3 standard library only, no network, no input files)
writes a single-sentence review of the Moon as a restaurant to
`/output/entry.txt` — one breath, 1–240 characters, deterministic:
every run writes the exact same bytes.

## The review

> The crater dining room is silent, the helmeted waiter serves twelve courses of grey dust under French names, and the bill — £480, plus a line for the oxygen — earns the place two stars: one for the view of Earth, one for the nerve.

## Verify determinism

```sh
./verify.sh
```

Runs `main.py` twice into separate outputs and compares them byte for byte.

## License

MIT — see [LICENSE](LICENSE).
