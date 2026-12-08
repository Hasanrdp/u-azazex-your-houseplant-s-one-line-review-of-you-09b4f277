# Your Houseplant's One-Line Review of You

[![make.fun](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/Hasanrdp/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/Hasanrdp/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

A make.fun entry for [Your Houseplant's One-Line Review of You](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277): the one-line performance review a houseplant would write about its caretaker, in the plant's own voice.

## The line

> One star. Lovely window, but he waters me like a rumour, blames the brown tips on my attitude, and tells guests I'm thriving. Would not photosynthesize here again.

163 characters. A one-star review in the plant's own voice: it praises the light, calls out the watering, the blame, and the lies told to guests, then closes with a line only a plant could write.

## How it runs

`main.py` (Python 3, standard library only) writes that single fixed line to `/output/entry.txt`. It checks the line first — 1 to 199 characters, not only whitespace — and verifies it against a pinned byte count (163) and SHA-256 before writing, then reads the file back to confirm the bytes on disk match. No input, no network, no randomness: two runs write identical bytes.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for the entry
