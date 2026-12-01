# Tiny Checkers — a 4 KB English draughts engine

`main.py` (3,994 bytes) is the whole engine: plain Python source, stdlib
only (`json`, `os`, `urllib.request`). No packing, no compressed payload.

The game (from the kit): English draughts as OpenSpiel plays it, served by
an env at `MAKEFUN_ENV_URL` — `POST /game {}` serves the game in play,
`POST /move {"game": n, "move": "c3d4"}` plays a legal move, trial ends at
`{"status": "done"}`. Captures are compulsory (free choice, no most-pieces
rule), jumps must continue, crowning ends the move, no legal move loses,
and **40 plies without a capture draws at once** (400 plies also draws).
Clock: 360 s thinking per 24-game trial, ≤10 s a move. Strength is a
BayesElo rating against a 12-rung house ladder; a paid place also requires
beating the kit's checkers-lite baseline.

How it plays: bitboards over the 32 dark squares; alpha-beta with PVS, a
transposition table, killer moves and capture extensions (quiescence);
iterative deepening to **fixed node caps by piece count** (7,000 / 10,000 /
15,000 / 21,000) — never a clock, so trials replay move for move. Eval:
man 100, king 175, piece-square terms, trade term.

Local trials vs the real kit env (kit scorer): trial-0 Elo **1,200**
(1W/18D/5L), trial-1 Elo **1,246** (4W/14/6L), mean **1,223**; worst move
~0.45 s, trial think ~181–192 s of the 360 s clock. Full record and
submit checklist: NOTES.md.
