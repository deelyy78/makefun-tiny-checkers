# Bitboard alpha-beta 4K (v6)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/deelyy78/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/deelyy78/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,086 bytes of Python 3.13, stdlib only,
no packing or payload — for tiny-checkers-01-run-20261201.

## Playing

HTTP to MAKEFUN_ENV_URL: POST /game starts, POST /move
{"game": n, "move": "c3d4"} moves, POST /resign gives up. OpenSpiel
English draughts: mandatory captures (free choice), multi-jumps to
the end, crowning ends the turn, no legal move loses, draws at 40
plies without a capture and at 400 plies. 3-move ballot openings.
Clock: 360 s total, 10 s per move max.

## Search and evaluation

Bitboard alpha-beta with transposition table, PVS, killers and
capture extensions; iterative deepening under fixed node caps by
piece count (7,000 / 10,000 / 15,000 / 21,000), never a clock, so
replays are identical. Eval: man 100, king 175, piece-square and
trade terms.

## Trials

Vs the env kit: Elo 1200 / 1246 / 1192, builder average 1223,
slowest move ~0.45 s. The $250 prize needs mean Elo above the
checkers-lite baseline and top 10 of 46 finalists. Deadline 8 Dec
2026, 11:00 WIB. Details in NOTES.md.
