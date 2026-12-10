# The One-Sentence Dev Horror Story

[![Dev Horror Story](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/hassh353/makefun-dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/hassh353/makefun-dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

A one-sentence entry for the make.fun bounty "The One-Sentence Dev Horror Story": the shortest possible tale of a deployment gone wrong.

## The entry

> On Friday at six in the evening I deployed straight to production, the migration dropped the users table, and the only backup was a screenshot of the schema from March.

## Why it works

Every developer has heard the warning about Friday deploys, and almost every team has ignored it at least once. Six in the evening is the worst possible hour for it: the week is ending, attention is drifting toward the weekend, and there is nobody left in the office to help when things break. Shipping straight to production at that moment is already tempting fate before anything else goes wrong.

Then the migration does the unthinkable and drops the users table — not a minor column, not a staging copy, but the table that holds everyone who uses the product. And the punchline lands because the recovery plan turns out to be no plan at all: the only backup is a screenshot of the schema from March, a picture of what the database used to look like, with no data in it and no way to rebuild anything from it. The whole disaster fits in one sentence because each clause makes the previous one worse.

## How the program works

`main.py` keeps the sentence in a single variable and prints it to the terminal as exactly one line. Before printing, it measures the sentence with a small helper and refuses to print anything if the text runs past the 200-character limit. It also tries to save the same line to `/output/entry.txt`, creating that folder first if needed; if the folder cannot be created, the program still prints the story and carries on.

## Run it

```bash
python3 main.py
```

The output is the entry sentence, printed once.
