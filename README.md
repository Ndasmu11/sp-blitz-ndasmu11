# sp-blitz-ndasmu11

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Ndasmu11/sp-blitz-ndasmu11/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Ndasmu11/sp-blitz-ndasmu11/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest-path query solver for large sparse directed graphs with
non-negative integer weights. Reads one case from `/input/<id>.in`, writes one
answer line per query to `/output/<id>.out`.

Queries are grouped by source so each Dijkstra run serves every query of that
source, stopping as soon as all its targets are settled. Nodes are stamped per
run instead of re-initialising distance arrays, adjacency is stored CSR-style,
and the heap is the stdlib `heapq`.

## Run it

```sh
python3 main.py <case.in> <case.out>
```

Without arguments it reads the single file in `/input` and writes to `/output`.
