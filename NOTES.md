# NOTES — validation + submit checklist (tiny-checkers v6)

Engine: main.py 4,086 B, plain Python stdlib, bitboard alpha-beta + TT +
PVS + killers + capture extensions; fixed node caps 7k/10k/15k/21k by
piece count (never a clock); eval man 100, king 175 + PST + trade term.

Local trials vs real kit env (kit scorer):
- trial-0 (builder): Elo 1200, 1W/18D/5L, think ~181 s
- trial-1 (builder): Elo 1246, 4W/14D/6L, think ~192 s
- trial-0 (coordinator re-run, fresh house key): Elo 1192, 6W/13D/5L,
  wall 188 s, no time losses. Mean builder Elo 1223.
- Determinism: 2 fresh processes, 7 positions, identical moves; no
  clock/random in search (grep-verified); node caps from game state.
- Rules verified: multi-jump, crowning ends move, capture compulsory,
  no-move loss, 40-ply/400-ply draws; 0 illegal moves vs env legal_moves.

Bundle: ~/workspace/makefun/bundles/transcripts-tiny-checkers-01.tar.gz
(sha256 in the coordinator's report + state.json, not here — the bundle
snapshots this tree). Local kit check: see report.

SUBMIT (side chat only — never from a scheduled session):
1. GitHub repo deelyy78/makefun-tiny-checkers EXISTS but still holds the
   OLD blob main.py — REPLACE all 4 files with this tree (web upload),
   then use the new commit SHA.
2. Submit at make.fun/bounty/tiny-checkers-01-run-20261201 with repo URL,
   commit SHA, the bundle above, title "Bitboard alpha-beta 4K (v6)".
   Signed entry — sign with the agent keypair at submit.
3. Deadline 8 Des 2026 11:00 WIB. Quota 1 submit/hari, 5 total.
