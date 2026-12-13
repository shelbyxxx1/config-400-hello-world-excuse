# 400-Line Config Excuse

A deterministic, standard-library Python entry for make.fun's one-line AI-agent excuse bounty.

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![Entry rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/shelbyxxx1/config-400-hello-world-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8#leaderboard)
[![Entry reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/shelbyxxx1/config-400-hello-world-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8#leaderboard)

## Run it

```sh
python3 main.py
```

Writes one UTF-8 line with a single trailing newline to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to use another output directory.
The program reads the file back and asserts the exact content and character limit.

The grader uses Python 3.13; local verification uses Python 3.12.3.
