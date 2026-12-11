# #34 Campaign-style wells: does B2′'s lead survive realistic well placement? (2026-12-09)

Follow-on to `scaling-and-new-methods-results.md`. Pre-registered as #34 in `experiments/REGISTRY.md` (commit c507682) before any code or well set existed; code in commit 8a7c473 (`wells.py --mode campaign`, `experiments/camp34.py`). Same benchmark as #20/#23 (surveys, splits, folds, candidates, success rule, scoring); only the wells change. 95% CIs by paired block bootstrap; Δ < 0 = B2′ better.

**Why:** every earlier result used random pseudo-wells. Real wells cluster around discoveries. Volve was rejected for this step (about 18 producers, nearly all successes, so a success/failure test has no power), and #32 rejected Penobscot by its pre-registered selection rule.

**Campaign rule (fixed before any run, not tuned):** the first third of the wells are placed at random (exploration). Each later well goes 6–25 traces from an earlier successful well with probability 0.7 (appraisal and development), otherwise at random. Compared with the random sets, the campaign sets have a success share of 0.35–0.59 (vs 0.20–0.38) and about half the nearest-neighbour spacing.

**Arms:** `ik_mapblk` re-run on the campaign wells (16 realizations, block CV), and the frozen B2′ (`run23/pfn.pt`, #23's procedure and features). On Kaggle the inputs were rebuilt byte-identical to the local ones, and the predictions came back with every checksum verified.

## Result: hypothesis SUPPORTED

| survey, wells | B2′ Brier | kriging Brier | Δ campaign [95% CI] | Δ random wells (#23) |
|---|---|---|---|---|
| Parihaka, 5 | 0.143 | 0.333 | **−0.190 [−0.317, −0.072]** | −0.010 |
| Parihaka, 15 | 0.121 | 0.150 | −0.029 [−0.120, +0.039] | +0.025 |
| Parihaka, 40 | 0.082 | 0.079 | +0.003 [−0.026, +0.032] | +0.018 |
| Parihaka, 300 | 0.063 | 0.058 | +0.006 [−0.014, +0.031] | +0.019 |
| F3, 5 | 0.148 | 0.313 | **−0.166 [−0.304, −0.053]** | −0.097 |
| F3, 15 | 0.109 | 0.238 | **−0.129 [−0.223, −0.048]** | −0.130 |
| F3, 40 | 0.122 | 0.197 | −0.075 [−0.175, +0.012] | −0.123 |
| F3, 300 | 0.071 | 0.112 | **−0.041 [−0.073, −0.013]** | −0.072 |

- Registered test: F3 is significantly better at 3 of 4 counts (5, 15 and 300 wells; 40 just misses), and Parihaka is significantly worse at none. Parihaka is significantly better at 5 wells. Drilling regret per candidate: Parihaka −0.118 at 5 wells, F3 −0.082 and −0.088 at 5 and 15 wells (all significant). The other cells are not significant.
- **Campaign minus random wells, same method (Brier):** kriging gets much worse at low counts: Parihaka +0.194 [+0.041, +0.359] at 5 wells and +0.060 at 15; F3 +0.088 at 5. B2′ barely moves: all Parihaka shifts are not significant (−0.011 to +0.015), and on F3 only 40 wells is significant (+0.034 [+0.006, +0.068]). At 300 wells on F3, kriging improves slightly (−0.023, significant).

## Reading
1. Clustered, discovery-seeking wells hurt kriging badly when wells are few: it spreads the over-sampled successes across unexplored ground (one Parihaka 5-well fold had Brier 0.649). B2′ is robust because its geology prior and the seismic features cover the unexplored areas.
2. As a result, B2′'s lead grows at 5–15 wells on both surveys, and its Parihaka deficit at 40/300 wells shrinks from about +0.019 to about +0.005 (not significant).
3. On F3 at 40/300 wells the lead narrows (−0.123 → −0.075, −0.072 → −0.041) but stays in B2′'s favour, because kriging benefits from dense sampling around the bodies.
4. Caveat: the campaign rule is one synthetic model of drilling behaviour; real campaigns differ. Both surveys remain development surveys. A blind test on a third labelled survey, or on real wells with failures, is still needed (outreach to data holders is under way).
