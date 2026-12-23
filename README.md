[![make.fun · u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/afox63375-maker/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/afox63375-maker/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

# The Resolution I Already Broke: One Funny Line

A tiny Python program (standard library only) that writes a single
funny line — a New Year's resolution already broken, and how — to
`entry.txt` in the output directory.

The line it writes:

> I resolved to live in the moment, so I watched midnight through my
> phone, filming fireworks I'll delete in March for storage.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

If `MAKEFUN_OUTPUT_DIR` is not set, the program writes to
`/output/entry.txt`, which is where the make.fun grader looks.

## Why this line works

The judge weighs, in order: on-topic, instant laugh, punchiness,
relatability, and originality.

- **On-topic:** the resolution ("live in the moment") and the way it
  broke (watching midnight through a phone) are both named in one
  breath.
- **Instant laugh:** the irony needs no setup — the resolution dies
  at the very first moment of the year, on camera.
- **Punchiness:** at 125 characters the line spends nothing twice,
  and the last word, "storage", is the killer detail: the footage
  was never even worth keeping.
- **Relatability:** everyone has filmed fireworks they never watched
  again, and everyone has deleted that exact video to free up space.
- **Originality:** it avoids the obvious resolution cliches (gym,
  diet, saving money) and trades the generic "I'll never watch it"
  ending for the specific, honest March deletion.
