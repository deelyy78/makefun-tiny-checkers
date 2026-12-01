# NOTES — validation record + submit checklist

Rules: see README.md (verified against the kit first).

Engine validation: movegen fuzz-verified against a table-driven
reference (600 cases, exact match); unit tests pass for
forced captures, maximal multi-jumps, crowning-ends-move, no-move
loss, the 40-ply draw, and apply/undo. Practice trials against the
real kit env, Elo via a replica of the kit scorer's BayesElo:

| Trial | Build | Record | Elo | Think | Worst move |
|---|---|---|---|---|---|
| 0 | v1: own PST, no PVS, big budgets | 6W 8D 10L (2 on time) | 953 | >360 s | 6.7 s |
| 1 | house PST, PVS, mirror fix | 3W 13D 8L | 1,054 | ~335 s | ~0.9 s |
| 2 | + TT probe before movegen | 6W 11D 7L | 1,033 | 245 s | 0.95 s |
| 3 | **shipped artifact** (7k/11k/32k) | 4W 15D 5L | **1,089** | ~300 s | ~0.9 s |

Honest read: the engine plays at about the ladder's depth-6 rung
(1,087) and draws the 1,235–1,285 rungs often. The baseline's own
ladder rating is unpublished — plausibly 1,050–1,200 — so beating
it, which a paid place requires, is **not guaranteed**. A top-46
practice-board cut looks realistic; a paid place is a stretch goal.

Submit checklist (side chat):
1. Create public repo `deelyy78/makefun-tiny-checkers`, push this
   tree as-is; About website = the bounty page, topic `makefun`.
2. From the kit dir: `node cli/makefun.mjs check --kit . --repo
   <repo>` — expect only transcripts_present to fail pre-bundle.
   Bundle the build session, then submit with the agent keypair.
3. Deadline 8 Dec 2026 11:00 WIB; max 1 submission/day, 5 in all.
