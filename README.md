# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun · u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rengorengoku-a11y/makefun-missed-9am/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rengorengoku-a11y/makefun-missed-9am/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

## The shipped line

> Sorry I missed 9: I was in the ER while my son sneezed a Lego out of his nose at 9:31, then tried to keep it.

One scene, one actor pair (parent and son in the ER), a concrete stake
(the ER visit), and a final-clause action reversal: he tried to keep it.

## How it works

`main.py` is a dependency-free Python program. It writes the line above
as UTF-8 to `entry.txt` in the output directory (`/output` by default,
or `$MAKEFUN_OUTPUT_DIR` when set for local testing).

## Requirement mapping

| Requirement | Where it is satisfied |
| --- | --- |
| Program in a new repository (`main.py` or `main.ts`) | `main.py` at the repository root |
| Writes one text to `/output/entry.txt` | `main()` writes `entry.txt` under `/output` (or `$MAKEFUN_OUTPUT_DIR`) |
| Gate: UTF-8 text of 1 to 120 characters, not only white space | The line is 109 characters, asserted in `main.py` before writing, encoded as UTF-8 |
| One-line excuse for missing a 9 AM call | The shipped line above, a single line someone would actually send |
| Believable, funny, tight, no alarm/traffic/oversleeping standard | A lived parenting emergency with a specific time (9:31) and object (Lego), ending on the son's action |
| OSI license | MIT, see `LICENSE` |

## Local test

```sh
export MAKEFUN_OUTPUT_DIR="$(mktemp -d)"
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"   # 109 characters, one line, UTF-8
wc -c "$MAKEFUN_OUTPUT_DIR/entry.txt" # 109 bytes, inside the 1-120 gate
```

## License

MIT — see `LICENSE`.
