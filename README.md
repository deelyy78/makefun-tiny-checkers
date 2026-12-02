# Bitboard alpha-beta 4K (v7)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/deelyy78/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/deelyy78/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,087 bytes of Python, stdlib
only, no packing — for tiny-checkers-01-run-20261201.
v7 = v6 search/eval, node caps ~1.5x.

## Playing

HTTP to MAKEFUN_ENV_URL: POST /game starts, POST /move
{"game": n, "move": "c3d4"} moves. English draughts:
mandatory captures, multi-jumps, crowning ends the
turn, no legal move loses, draws at 40 plies without
a capture, 400 plies total. 3-move ballots. Clock:
360 s, 10 s/move max.

## Search and evaluation

Bitboard alpha-beta, transposition table, PVS, killers,
capture extensions; iterative deepening under fixed
node caps by piece count (11,000 / 15,000 / 22,000 /
32,000), never a clock, so replays are identical.
Eval: man 100, king 175, piece-square, trade terms.

## Trials

Env kit: Elo 1282 / 1179 on trial-0 / trial-1 (v6:
1200 / 1246); 1275 vs 1195 paired on trial-2. Think
224–289 s. See NOTES.md.
