# One-Sentence Moon Restaurant Review

[![make.fun bounty](https://img.shields.io/badge/make.fun-One--Sentence%20Moon%20Restaurant%20Review-blue)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry%20%40git-green)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![make.fun](https://img.shields.io/badge/make.fun-live%20bounty-orange)](https://make.fun)

Entry for the [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) bounty on make.fun.

## What it does

`main.py` (Python 3 standard library only, no network, no input files)
writes a single-sentence review of the Moon as a restaurant to
`/output/entry.txt` — one breath, 1–240 characters, deterministic:
every run writes the exact same bytes.

## The review

> The crater dining room is hushed, the helmeted waiter never speaks, the food is grey dust under French names, and I have booked my return — not for the cooking, but because the cloakroom holds my spacesuit and the walk home has no air.

## Verify determinism

```sh
./verify.sh
```

Runs `main.py` twice into separate outputs and compares them byte for byte.

## License

MIT — see [LICENSE](LICENSE).
