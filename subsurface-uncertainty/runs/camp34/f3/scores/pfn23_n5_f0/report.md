# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.213 | 0.784 | 0.199 | 0.747 | 0.25 | 7/338 | 48.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.231 | 3.188 | 0.231 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.231 | 3.188 | 0.231 | 0.500 | 0.50 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn23): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 296 | 0.03 | 0.23 |
| 0.1-0.2 | 17 | 0.15 | 0.24 |
| 0.2-0.3 | 10 | 0.23 | 0.50 |
| 0.3-0.4 | 7 | 0.34 | 0.14 |
| 0.4-0.5 | 8 | 0.43 | 0.12 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1321 [-0.0405, +0.2358]
- lineament_between_candidate_and_nearest_well: +0.0278 [-0.0013, +0.0720]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1329 [-0.1184, +0.2502]
- lineament_between_candidate_and_nearest_well: +0.0317 [+0.0006, +0.0776] *

**pfn23 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0007 [-0.0145, +0.0733]
- lineament_between_candidate_and_nearest_well: -0.0039 [-0.0157, -0.0006] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
