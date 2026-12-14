# the-honest-excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/WaterRainCat/the-honest-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/WaterRainCat/the-honest-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

An entry for the make.fun **The Honest Excuse**: one line, the excuse you
give your boss for missing a deadline, honest enough that it might
actually work, at most 280 characters.

> I started late because I was sure it was a two-hour job, and I have been sure of that for three days.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write
to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and the
resulting file has mode 0644. See `IDEA.md` for the candidate lines considered
and why this one was chosen.
