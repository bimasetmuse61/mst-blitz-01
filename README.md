# Minimum Spanning Tree Blitz — Fastest Solver Wins

Exact MST solver in pure-stdlib Python 3.13 for
[u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Program

`main.py` reads the single graph file from `/input/<id>.in` and writes the
exact MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

Input: first line `n m`, then `m` lines `u v w` (0-based vertices,
`0 <= w < 2**62`). Loops and repeated edges are handled; a one-vertex
graph answers `0`. The answer can exceed 2**63, so all arithmetic uses
exact Python integers — never floats.

## Algorithm

Kruskal's algorithm with union-find:

- The whole input is read as bytes and split once; numbers are converted
  with the C-level `map(int, ...)`; edges become `(weight, u, v)` triples
  sorted by Timsort.
- Union-find with iterative path halving (inlined in the main loop, no
  function-call overhead) and union by size.
- The loop stops as soon as `n - 1` tree edges are taken.

Standard library only, no network, no output on stdout.

## Local verification

All 7 public examples pass against `examples/reference` (see the kit);
the practice test (17,600 vertices, 50,600 edges) runs in ~0.2 s
including Python startup on this machine.

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bimasetmuse61/mst-blitz-01/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bimasetmuse61/mst-blitz-01/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
