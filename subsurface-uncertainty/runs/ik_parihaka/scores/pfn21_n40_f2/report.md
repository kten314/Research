# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.072 | 0.237 | 0.074 | 0.957 | 0.78 | 81/273 | 9.6 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (pfn21): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 151 | 0.02 | 0.00 |
| 0.1-0.2 | 15 | 0.15 | 0.00 |
| 0.2-0.3 | 17 | 0.24 | 0.06 |
| 0.3-0.4 | 8 | 0.35 | 0.38 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 3 | 0.56 | 1.00 |
| 0.6-0.7 | 2 | 0.64 | 1.00 |
| 0.7-0.8 | 2 | 0.73 | 1.00 |
| 0.8-0.9 | 39 | 0.86 | 0.74 |
| 0.9-1.0 | 32 | 0.93 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0445 [-0.0048, +0.1088]
- lineament_between_candidate_and_nearest_well: +0.0076 [-0.0043, +0.0175]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**pfn21 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0284 [-0.0030, +0.0886]
- lineament_between_candidate_and_nearest_well: +0.0142 [-0.0099, +0.0370]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
