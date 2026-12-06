# Tiny Checkers — 4 KB Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/egganaufal/mf-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/egganaufal/mf-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete checkers engine in 4,047 bytes of Python: 32-square bitboards, negamax alpha-beta with iterative deepening (12,000-node budget), quiescence on captures, transposition table, killer moves, and a material + piece-square evaluation. Fully deterministic — no clock, no randomness.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:<port> python3 main.py
```

The engine talks HTTP to the make.fun environment server (`/game`, `/move`) and plays until the trial ends.

---

<sub>Entered on [make.fun](https://make.fun/?ref=bgcz4w0h&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
