# #35 B2′ vs geostatistics that uses the same seismic (step D, 2026-12-10)

Follow-on to `campaign-wells-34-results.md`. Registered as #35 (commit 07e3ae5) before any rival code ran; code `experiments/riv35.py` (commit b196308 plus a speed-only change, verified identical). Same benchmark as #20/#23/#34; 95% CIs by paired block bootstrap; Δ < 0 means B2′ is better.

**Step 0 (blind seal):** neither survey has unseen data. F3's labels cover the full volume, including the benchmark's test regions, and Parihaka's test labels are not public. So the methods are frozen instead: B2′ = `run23/pfn.pt` plus these rivals' code. They run once, unchanged, on the first new labelled survey or real-well set.

**Rivals.** Each gets the 8 label-free seismic maps B2′ reads, plus 4 hand attributes. Every choice is made by leave-one-block-out CV on the fold's training wells only.
- **`rk35`, kriging with a seismic trend:** the trend is chosen among none, each single map, each pair, and ridge regression on all 12.
- **`cck35`, collocated cokriging / cosimulation (Markov model 1):** the secondary is the best calibrated trend, and ρ is estimated out of fold. Realizations come from conditioning by cokriging; it was tested to reproduce the cokriging variance exactly.
- **`gb35`, attribute ML:** logistic regression or gradient boosting on the maps plus coordinates.
- **`best35`, the practitioner's pick:** per fold, the rival with the best CV Brier on the training wells.

## Result: B2′ beats the CV-chosen rival in 11 of 16 cells, loses in 1

| | Parihaka 5 | 15 | 40 | 300 | F3 5 | 15 | 40 | 300 |
|---|---|---|---|---|---|---|---|---|
| Random wells: Δ vs `best35` | **−0.157** | +0.010 | +0.010 | **+0.019** (B2′ worse) | **−0.235** | **−0.181** | **−0.134** | **−0.054** |
| Campaign wells: Δ vs `best35` | **−0.110** | **−0.133** | **−0.060** | −0.012 | **−0.185** | **−0.255** | **−0.088** | −0.029 |
| Random wells: Δ vs best rival in hindsight | **−0.076** | +0.012 | +0.004 | **+0.020** | −0.052 | **−0.106** | **−0.066** | −0.029 |
| Campaign wells: Δ vs best rival in hindsight | **−0.128** | −0.034 | −0.007 | +0.006 | **−0.111** | **−0.146** | −0.018 | −0.019 |

Bold = significant.

- **Even against the best rival picked in hindsight** for each cell (a deliberately stacked bar), B2′ is significantly better in 6 cells, worse in 1 (Parihaka, 300 random wells) and tied in 9.
- **Rivals vs plain kriging:** seismic-aware geostatistics rarely beats wells-only kriging here. The CV-chosen rival is significantly better only at F3, 300 random wells (−0.018), and significantly worse in 4 cells, mostly with few wells.
  - Trend kriging is the weakest arm with few wells: it fits a trend to a handful of wells and extrapolates it.
  - Collocated cokriging is the most robust arm. With ≤ 15 wells its estimated correlation is usually 0, so it falls back to plain kriging.
- **Block-volume uncertainty (CRPS):** neither simulating rival improves on kriging overall. Trend kriging is worse with few wells; collocated cosimulation is never significantly better.
- **Predictions:**
  - P1 failed: the rivals did not close half of B2′'s F3 gap.
  - P2 passed: B2′ beat them on F3 at 5 and 15 wells, on both well sets.
  - P3 failed: Parihaka was not a tie. B2′ wins with few wells and loses only at 300 random wells.

## Reading
1. B2′'s advantage is not just "it has seismic". Given the same seismic, calibrated to the wells the way a practitioner would, geostatistics gains little or loses, while B2′'s prior makes the features usable from a few wells.
2. The remaining weakness is dense, random wells on Parihaka, where a kriging-family method is still slightly better (+0.019).
3. Caveats:
   - An expert choosing one attribute by interpretation, rather than by CV among 81 candidates, might do better than these rivals.
   - The answer key is seismic-interpreted on both surveys.
   - Both are development surveys; the blind test is still to come.
4. Next (step E): use B2′ as the secondary in collocated cosimulation, to give volume ranges. Cosimulation driven by the calibrated seismic did not improve block CRPS here, so this is the obvious test.
