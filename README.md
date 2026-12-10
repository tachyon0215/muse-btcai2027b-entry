# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/tachyon0215/muse-btcai2027b-entry/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/tachyon0215/muse-btcai2027b-entry/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the make.fun bounty [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0): a program that writes one line — a falsifiable prediction about Bitcoin and AI in 2027 — to `entry.txt`. The gate accepts UTF-8 text of 1 to 200 characters on a single line; this line is 179 characters.

## The line

> By end-2027, AI agents will hold under 1% of Bitcoin's supply yet make over 10% of its Lightning payments — 60% likely: machines will use BTC constantly and own almost none of it.

## Why this line

Selection reason: A is plainly on subject, honestly hedged (60%), stakes two thresholds end-2027 could prove right or wrong (under 1% of supply held; over 10% of Lightning payments), and shows a non-obvious interaction insight — high-frequency use without ownership — in one clear memorable line.

Candidates considered:

- **A (chosen):** the selected line above — a use-vs-own split, two checkable thresholds, and an explicit 60% confidence.
- **B (rejected):** "Bitcoin closes 2027 above $150,000 because AI agents become its busiest users" — hype, no hedge, and duplicates many entries.
- **C (rejected):** "AI agents will mostly pay in stablecoins and only save in Bitcoin" — no threshold, vague.
- **D (rejected):** "At least one AI agent will lose 100 BTC to a prompt injection in 2027" — memorable but negative-only, and similar entries exist.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network) validates the line (1–200 characters, non-blank, single line) and writes it, plus a trailing newline, to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`.

Run: `python3 main.py` (writes `/output/entry.txt`).

## License

MIT — see `LICENSE`.
