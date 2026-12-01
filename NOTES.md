# Validation notes — tiny-checkers-01

Trials (local, vs the env kit, kit scorer): trial-0 Elo 1200
(1 W / 18 D / 5 L, ~181 s thinking); trial-1 Elo 1246 (4 / 14 / 6,
~192 s); coordinator repeat of trial-0, fresh house key: Elo 1192
(6 / 13 / 5, 188 s wall, zero time losses). Builder average 1223;
slowest move ~0.45 s (limit 10 s).

Determinism: no clock, no randomness, fixed node caps 7,000 /
10,000 / 15,000 / 21,000 by piece count. Two fresh processes chose
the same move from each of 7 positions, identical every time, so a
replayed trial reproduces it exactly.

Rules verified vs the env's legal_moves: multi-jump, crowning ends
the turn, mandatory capture, no-move loses, 40-ply and 400-ply
draws. Zero illegal moves in all trials.

Submit checklist (side chat only): (1) repo
deelyy78/makefun-tiny-checkers still holds the old blob version —
replace all four files via web upload, never push from here;
(2) bundle ~/workspace/makefun/bundles/transcripts-tiny-checkers-01.tar.gz;
(3) submit with repo URL, commit SHA, bundle, title "Bitboard
alpha-beta 4K (v6)"; (4) deadline 8 Dec 2026 11:00 WIB, 1
submit/day, 5 total; prize only if mean Elo beats checkers-lite
and rank is top 10 of 46.
