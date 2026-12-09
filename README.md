# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/coblienk/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/coblienk/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast exact Dijkstra solver for the Shortest Path Blitz bounty. Reads one case from `/input/<id>.in` and writes one answer per query to `/output/<id>.out`: the exact minimum total weight from `s` to `t`, or `-1` when unreachable. Queries are grouped by distinct source; Dijkstra (heapq) runs once per source and stops as soon as every target of that source is settled. Distances use version-stamped arrays so a new source costs O(1) setup, input is parsed with `bytes.split` + `map(int)`, and all arithmetic is exact Python int (path totals reach ~10^16, past float precision).

## Run it

```sh
python3 main.py <case.in> <out>
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wmc82fd2&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
