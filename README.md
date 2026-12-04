# Turn $25 Into More in 7 Days: One Line

[![make.fun · u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/rayarvan77/turn-25-into-more/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/rayarvan77/turn-25-into-more/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

An entry for the [make.fun](https://make.fun) bounty **Turn $25 Into More in 7 Days: One Line** — write one short line setting out how to turn 25 dollars into as much money as possible within 7 days.

## The plan

> Spend $25 on a $12 squeegee, $8 bucket and $5 soap, then sell $20 window cleans door-to-door from Monday morning; 3 jobs a day clears $420 by Sunday, and if nobody books, wash cars for $15 instead.

## Why it works

- **The $25 is fully accounted for:** $12 squeegee + $8 bucket + $5 soap = $25 exactly, and the kit is reusable, so every dollar after day one is margin.
- **The numbers check out:** 3 jobs a day at $20, for 7 days, is $420 gross — a target a stranger can verify with a calculator before starting.
- **It starts Monday morning:** no account, no listing, no waiting — knock on doors with the kit in hand, and the fallback (wash cars for $15) is already in the line if windows do not sell. One line, one route, one backup.

## How it works

`main.py` is Python 3.13 standard library only and fully deterministic: it writes the fixed plan above to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when run locally). The text is 197 characters, inside the 1–240 character gate, and a single line.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
