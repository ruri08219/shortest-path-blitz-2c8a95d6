# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ruri08219/shortest-path-blitz-2c8a95d6/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ruri08219/shortest-path-blitz-2c8a95d6/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast Python 3.13 single-source shortest path solver, written for the
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty on [make.fun](https://make.fun).

## The task

For each query `(s, t)`, write the exact minimum total weight of a directed
path from `s` to `t`, or `-1` when `t` cannot be reached. Input: one line
with `N M Q`, then `M` lines `u v w` (directed edge, non-negative integer
weight), then `Q` lines `s t`. Answers are exact integers — some pass
2^53, so no floats anywhere.

## How it runs

`main.py` reads the case from `/input/<id>.in` (the only file in `/input`)
and writes one answer line per query to `/output/<id>.out`.

## How it is fast

- One Dijkstra run per distinct query source, never one per query; repeated
  `(s, t)` pairs share the answer.
- Each run stops the moment its last target is settled.
- Stamp-based distances: no per-source list allocation and no reset loop,
  which matters on the many-sources test (291 sources).
- Fast bulk parsing with `sys.stdin`-style `bytes.split()` on the whole file.

## Results

| Case | Time |
| --- | --- |
| p1-practice (13,003 nodes, 27,207 edges, 10,000 queries) | 0.120 s |
| Synthetic 20,000-node chain, 10,002 queries, weights up to 10^12 | 0.136 s |
| Synthetic 21,003-node fan-out, 10,000 queries | 0.141 s |
| Synthetic 150 small graphs, 1,050 queries from 1,050 sources | 0.079 s |
| Synthetic 12,100-node road grid, 10,002 queries | 0.080 s |

Correctness: all 4 public examples from the kit match their reference
outputs exactly; 300 random small graphs checked against Floyd-Warshall,
0 mismatches (including weight-0 edges, parallel edges, self-loops,
unreachable targets, and `s = t`).

## Run

```sh
python3 main.py
```

## Referral

Built with make.fun — try it yourself: https://make.fun/r/e2sxs7f4
