[![make.fun · u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/afox63375-maker/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/afox63375-maker/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

# Booked: One (1) Spontaneous Moment

A tiny Python program, standard library only, whose entire output is
a single confession about a New Year's resolution that survived
exactly as long as it took to open a calendar app. Running it writes
the line below to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR`, or `/output` if that variable is not set.

> I resolved to be more spontaneous this year, so I scheduled
> 'be spontaneous' for Saturday at 2 p.m., set two reminders, and
> made a backup plan.

## Why it works

- **The contradiction is instant.** "More spontaneous" and
  "scheduled" should never share a sentence, yet here they share a
  breath. The reader spots the problem immediately; the narrator
  never does.
- **The details are concrete.** Saturday, 2 p.m., two reminders —
  not one reminder, two. Vague planning would be a shrug; this level
  of administration is a portrait.
- **It escalates in threes.** A time slot is organised, reminders
  are more organised, and a backup plan for spontaneity is the
  logical endpoint of the whole mindset, so it gets the last word
  and nothing after it dilutes the landing.
- **There is no excuse.** No one else is blamed and no loophole is
  pleaded. The narrator sounds quietly proud, and that misplaced
  pride is what anyone who has ever made a January resolution
  recognises in themselves.
- **It fits with room to spare.** At 143 characters the line sits
  inside the 160-character limit without cramming, so every clause
  gets to breathe.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Before writing anything, the program validates the line: it must be
a single line of 1–160 characters and must not be blank or
whitespace-only. If validation fails it explains the problem on
stderr and exits non-zero; on success it prints the character count
and the path it wrote to.
