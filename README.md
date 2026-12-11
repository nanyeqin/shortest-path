[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nanyeqin/shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nanyeqin/shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# shortest-path

Exact shortest-path solver for [make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6). For each query (s, t) it writes the least total weight of a directed path from s to t, or -1 when t is unreachable. Exact integers throughout — path weights can pass 2^53, so no floats anywhere.

Method: Dijkstra (heapq) once per distinct source, with that source's queries grouped by target. A run stops as soon as every target of its source is settled, so it never searches past the last target asked. Repeated (s, t) pairs are answered from the same run. s == t is 0 without any search, and with no edges at all every answer is 0 or -1. Parallel edges and weight-0 edges (including 0-cycles) are handled by plain Dijkstra: every edge is relaxed, nothing is dropped.

## Run

```sh
python3 main.py
```

Python 3.13, standard library only. Reads one case from `/input/<id>.in` and writes answers to `/output/<id>.out`.

## Verification

All 4 public examples in the kit pass (ex1-brief, ex2-edges, ex3-single, p1-practice); the practice test runs in 0.082 s locally. The solver also matches a naive O(V^2) Dijkstra exactly on 300 random differential cases (parallel edges, self-loops, weight-0 edges, unreachable targets, weights up to 10^12).
