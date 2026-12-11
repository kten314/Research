# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.127 | 0.392 | 0.145 | 0.847 | 0.74 | 106/338 | 33.2 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn21): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 143 | 0.03 | 0.08 |
| 0.1-0.2 | 32 | 0.15 | 0.28 |
| 0.2-0.3 | 24 | 0.24 | 0.04 |
| 0.3-0.4 | 33 | 0.35 | 0.03 |
| 0.4-0.5 | 21 | 0.45 | 0.10 |
| 0.5-0.6 | 15 | 0.55 | 0.20 |
| 0.6-0.7 | 15 | 0.65 | 0.33 |
| 0.7-0.8 | 12 | 0.75 | 0.50 |
| 0.8-0.9 | 12 | 0.85 | 0.75 |
| 0.9-1.0 | 31 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0247 [-0.0275, +0.0882]
- lineament_between_candidate_and_nearest_well: +0.0083 [-0.0567, +0.0701]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**pfn21 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0389 [-0.0246, +0.1144]
- lineament_between_candidate_and_nearest_well: -0.0071 [-0.0500, +0.0348]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
