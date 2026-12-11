# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.194 | 0.587 | 0.236 | 0.847 | 0.76 | 201/334 | 56.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.267 | 0.727 | 0.273 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.265 | 0.723 | 0.272 | 0.662 | 0.55 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0494, ECE 0.0497, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 36 | 0.04 | 0.00 |
| 0.1-0.2 | 51 | 0.15 | 0.00 |
| 0.2-0.3 | 14 | 0.25 | 0.14 |
| 0.3-0.4 | 32 | 0.35 | 0.28 |
| 0.4-0.5 | 25 | 0.44 | 0.16 |
| 0.5-0.6 | 61 | 0.53 | 0.20 |
| 0.6-0.7 | 24 | 0.65 | 0.08 |
| 0.7-0.8 | 9 | 0.75 | 0.11 |
| 0.8-0.9 | 34 | 0.85 | 0.38 |
| 0.9-1.0 | 48 | 0.98 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0511 [+0.0208, +0.0821] *
- lineament_between_candidate_and_nearest_well: -0.0233 [-0.0625, +0.0408]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0052, +0.0101]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0050, +0.0362]

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0504 [+0.0138, +0.0829] *
- lineament_between_candidate_and_nearest_well: -0.0216 [-0.0582, +0.0200]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
