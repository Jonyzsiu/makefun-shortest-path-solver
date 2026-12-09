# makefun-shortest-path-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Jonyzsiu/makefun-shortest-path-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Jonyzsiu/makefun-shortest-path-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest shortest-path solver in pure Python 3.13 (standard library only). For each query (s, t) it writes the least total weight of a directed path from s to t, or -1 when t is unreachable. Queries are grouped by source; each distinct source runs Dijkstra once with a binary heap and exact integers (no floats, so answers past 2^53 stay exact), stopping as soon as every target asked from that source is settled. Zero-weight edges, self-loops, parallel edges and s = t (answer 0) are all handled.

## Run it

```sh
python3 main.py
```

The program reads the single case file from `/input/<id>.in` and writes one answer per query to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vf6yenpr&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
