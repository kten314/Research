# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.166 | 0.476 | 0.174 | 0.840 | 0.68 | 135/338 | 43.8 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn21): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.02 | 0.05 |
| 0.1-0.2 | 28 | 0.15 | 0.29 |
| 0.2-0.3 | 20 | 0.26 | 0.15 |
| 0.3-0.4 | 23 | 0.36 | 0.13 |
| 0.4-0.5 | 20 | 0.45 | 0.10 |
| 0.5-0.6 | 16 | 0.55 | 0.19 |
| 0.6-0.7 | 17 | 0.65 | 0.18 |
| 0.7-0.8 | 26 | 0.74 | 0.23 |
| 0.8-0.9 | 19 | 0.84 | 0.42 |
| 0.9-1.0 | 38 | 0.96 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0450 [-0.0375, +0.1802]
- lineament_between_candidate_and_nearest_well: +0.0067 [-0.0420, +0.0274]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**pfn21 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0526 [-0.0202, +0.2482]
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0556, +0.0055]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
