[![make.fun · u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/afox63375-maker/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/afox63375-maker/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

# Spontaneity, Scheduled

A small standard-library Python program that delivers one confession:
a New Year's resolution that was technically kept in the calendar and
broken everywhere else. It writes the line to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR`, falling back to `/output` when that variable is
unset.

> I resolved to be more spontaneous this year, so I scheduled
> 'be spontaneous' for Saturday at 2 p.m., set two reminders, and
> made a backup plan.

## Why it works

- The resolution and the betrayal arrive in the same breath: wanting
  to be spontaneous, then reaching straight for a diary.
- Specifics do the heavy lifting — Saturday, 2 p.m., two reminders —
  because a vague "I planned it" would not paint the same picture.
- The escalation is deliberate. Each clause is more organised than
  the one before, so the final "backup plan" lands as the punchline
  rather than just another detail.
- Nobody is blamed and no excuse is offered. The speaker thinks this
  counts, and that misplaced confidence is the relatable part.
- At 143 characters it sits comfortably inside the 160-character
  limit while still leaving room for the joke to breathe.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Before writing, the program checks that the line is a single line of
1–160 characters and is not blank, then prints a short confirmation
with the character count and the path it wrote to.
