# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.080 | 0.301 | 0.099 | 0.952 | 0.78 | 84/273 | 8.8 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (tta27k): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 150 | 0.01 | 0.00 |
| 0.1-0.2 | 7 | 0.16 | 0.00 |
| 0.2-0.3 | 15 | 0.26 | 0.00 |
| 0.3-0.4 | 17 | 0.34 | 0.12 |
| 0.4-0.5 | 2 | 0.48 | 1.00 |
| 0.5-0.6 | 4 | 0.54 | 0.75 |
| 0.6-0.7 | 3 | 0.66 | 0.67 |
| 0.7-0.8 | 2 | 0.72 | 1.00 |
| 0.8-0.9 | 13 | 0.86 | 0.77 |
| 0.9-1.0 | 60 | 0.97 | 0.77 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0577 [+0.0000, +0.1260] *
- lineament_between_candidate_and_nearest_well: +0.0087 [-0.0044, +0.0206]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**tta27k minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0415 [-0.0030, +0.1050]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0099, +0.0378]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
