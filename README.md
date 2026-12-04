[![make.fun · u-kangdanker-the-one-line-laugh-off-2ad8b2c9](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/lycann666/the-one-line-laugh-off/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/lycann666/the-one-line-laugh-off/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# The One-Line Laugh-Off

Entry for [The One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) (make.fun, program/v1): one funny line, short enough to read in a breath, whole enough to land on its own.

## The line

> Spotify's algorithm knows my mood better than my therapist does, and it charges me less to tell me I'm sad.

107 characters. Two twists in one breath: the algorithm replaces the therapist (role), and it costs less to be told you're sad (economics).

## How to run

```sh
python3 main.py
```

Writes the line exactly as above to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), UTF-8, no trailing newline. The program is deterministic and self-checks: it reads the file back and fails hard if a single byte drifts from the winning line.
