# Tiny Checkers — a 4 KB English draughts engine

`main.py` (3,976 bytes) is the whole engine: one self-extracting
Python file (an lzma payload, expressly allowed; payload + unpacker
together are the 3,976 bytes). Python 3.13, stdlib only.

The game (from the kit): English draughts as OpenSpiel plays it,
served by an env at `MAKEFUN_ENV_URL` — `POST /game {}` serves the
game in play, `POST /move {"game": n, "move": "c3d4"}` plays a legal
move, trial ends at `{"status": "done"}`. Captures are compulsory
(free choice, no most-pieces rule), jumps must continue, crowning
ends the move, no legal move loses, and **40 plies without a capture
draws at once** (only captures reset; 400 plies also draws). Clock:
360 s thinking per 24-game trial, ≤10 s a move. Strength is a
BayesElo rating against a 12-rung house ladder; a paid place also
requires beating the kit's checkers-lite baseline.

How it plays: bitboards over the 32 dark squares; shift-based move
generation; negamax alpha-beta with PVS, a transposition table,
history ordering and capture extensions; iterative deepening to
fixed node budgets (7k / 11k / 32k by piece count) — never a clock,
so trials replay move for move. Eval: man 100, king 290 (the ladder
values a king at only 130), house piece-square shapes, trade term.

Validation: four practice trials against the real kit env gave Elo
953 → 1,054 → 1,033 → **1,089** for the shipped build, no time losses
after the first build, worst move ~1 s. Full record and submit
checklist: NOTES.md.
