# Tiny Checkers Engine

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hanifwidi/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hanifwidi/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in a single
`main.py` of under 4,096 bytes, Python 3.13 standard library only, written
for the make.fun bounty
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## How it plays

- Negamax with alpha-beta pruning, iterative deepening under a **fixed
  node budget** (20,000 nodes per move) — never clock-based, so every
  trial replays byte for byte.
- Transposition table, move ordering (transposition move, captures,
  crowning), quiescence through forced captures.
- Evaluation: material (man 100, king 275) + piece-square tables +
  back-rank guard.
- Draw-aware: the search scores a line that reaches 40 plies without a
  capture as a draw, so it pushes for progress when ahead and seeks
  draws when behind.
- No model calls, no network except the env, no other files read.

## Layout

- `main.py` — the whole engine (3,874 bytes).
- `LICENSE` — MIT.
- `BUILD-NOTES.md` — practice results and how it was built.
