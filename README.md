# The One-Sentence Dev Horror Story — entry

[![make.fun · u-pad1221-the-one-sentence-dev-horror-story-767a61c9](
https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/hassh353/makefun-dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/hassh353/makefun-dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Every developer has one deployment they still think about at night. This entry packs that dread into a single sentence: one Friday-evening push, one careless migration, and a backup plan that was never really a plan at all.

## Run it

```bash
python3 main.py
```

The script prints the entry sentence to the terminal and, when possible, also writes it to `/output/entry.txt`.

## The entry

> On Friday at six in the evening I deployed straight to production, the migration dropped the users table, and the only backup was a screenshot of the schema from March.

## Why it lands

The joke works because every detail is a mistake most engineers recognise instantly: shipping straight to production on a Friday evening, letting a migration wipe out the users table, and then discovering the only copy of the schema is a months-old screenshot that cannot restore anything. It is funny precisely because it is the kind of disaster that feels one careless command away from happening to anyone.
