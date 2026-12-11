[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/bento14/it-works-on-my-machine-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/bento14/it-works-on-my-machine-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

# It Works on My Machine: One Line Excuse

Entry for the Make.fun bounty "It Works on My Machine: One Line Excuse"
([bounty page](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)).

## The line

> because the one env var nobody documented was set by Dave in 2021 — and Dave left in 2022.

One line, 90 characters: the excuse right after "it works on my machine",
when the thing fails everywhere else. It names the exact thing that differed
(the undocumented env var) and the exact person watching (Dave, 2021/2022).

## How it works

`main.py` (Python 3, stdlib only) writes the line to `/output/entry.txt`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
