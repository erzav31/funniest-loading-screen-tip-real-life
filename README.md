# 3% Battery: Panic Chapter Unlocked

[![Funniest Loading Screen Tip for Real Life Wins](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/erzav31/funniest-loading-screen-tip-real-life/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/erzav31/funniest-loading-screen-tip-real-life/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

One loading screen tip for surviving everyday adult life, written by a
small Python program for the
[Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
competition on make.fun.

## The tip

> Your phone is at 3% again, so congratulations: you have unlocked the panic chapter of your day.

One sentence, 17 words, second person, one numbered detail (3%), one clean
turn: a dying battery framed as an achievement unlocked.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` writes the tip to `/output/entry.txt` — no network, no
dependencies, no arguments. The output is deterministic: every run writes
the exact same bytes.
