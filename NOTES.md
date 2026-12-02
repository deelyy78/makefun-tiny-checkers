# Validation notes — tiny-checkers-01 (v7)

Change vs v6: node caps (7,10,15,21)k -> (11,15,22,32)k
by piece count; search/eval unchanged.

Trials (local, env kit + kit scorer, 24 games each;
env draws a fresh house seed per run, repeats vary):
- v6 baseline, trial-2: Elo 1195, think 181 s.
- v7, trial-2: Elo 1275 (W10 D8 L6), think 262 s, slowest
  move 0.53 s; repeat run 1232.
- v7 final, trial-0: Elo 1282 (3/13/8), think 289 s.
- v7 final, trial-1: Elo 1179 (4/13/7), think 224 s.
- v6 avg (trial-0/1) 1223; v7 finals avg 1230, +80 on
  the paired trial-2 gauntlet.
Rejected: caps x1.67 (1239, think 336 s — too near the
360 s clock); TT clear 2^19 (1155). Zero time losses /
illegal moves in all v7 trials.

Determinism: no clock, no randomness, fixed node caps;
two fresh processes picked identical moves from 7 test
positions (incl. captures); search code is v6's.

Submit checklist (side chat only): (1) replace all four
files in deelyy78/makefun-tiny-checkers with this tree
via web upload, never push from here; (2) REBUILD the
transcript bundle incl. the v7 tuning session — the v6
bundle does not cover the caps line; (3) submit with
repo URL, new commit SHA, bundle, title "Bitboard
alpha-beta 4K (v7)"; (4) deadline 8 Dec 2026 11:00 WIB,
1 submit/day, 5 total (v6 was #1); prize needs mean
Elo above checkers-lite, top 10 of 46.
