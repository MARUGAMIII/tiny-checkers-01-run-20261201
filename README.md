# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/MARUGAMIII/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/MARUGAMIII/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of pure Python (standard library only). Alpha-beta search with iterative deepening to a fixed node budget, a transposition table, killer and history move ordering, capture quiescence, and a material + piece-square + trade evaluation. It plays English draughts (OpenSpiel rules) against the house ladder through the make.fun env, one game after another, deterministic: the same position always gets the same move.

Revision: node budget raised 10,000 → 20,000 nodes/move and max iterative-deepening depth 12 → 14, after the local grader showed only 97 s of the 360 s trial clock in use (max 186 ms/move) — the search was clock-starved, not node-starved. Local grade (kit `grade-local`, practice trial-0): Elo 1,161, 8 wins / 10 draws / 6 losses, 2,350 plies to spare, before this revision.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=0ynytmzy&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
