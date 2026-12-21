# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.209 | 0.608 | 0.142 | 0.562 | 0.27 | 137/348 | 67.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.360 | 0.923 | 0.414 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.351 | 0.904 | 0.425 | 0.824 | 0.90 | 348/348 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs39): Brier 0.0573, ECE 0.0471, reservoir fraction 0.056.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.03 | 0.25 |
| 0.1-0.2 | 29 | 0.17 | 0.24 |
| 0.2-0.3 | 35 | 0.25 | 0.09 |
| 0.3-0.4 | 143 | 0.35 | 0.26 |
| 0.4-0.5 | 62 | 0.44 | 0.34 |
| 0.5-0.6 | 61 | 0.52 | 0.20 |
| 0.6-0.7 | 13 | 0.65 | 0.54 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0251 [-0.0728, +0.0058]
- lineament_between_candidate_and_nearest_well: -0.0346 [-0.0820, +0.0004]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0444 [+0.0110, +0.1047] *
- lineament_between_candidate_and_nearest_well: +0.0507 [-0.0078, +0.0552]

**ccs39 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0695 [-0.1792, -0.0131] *
- lineament_between_candidate_and_nearest_well: -0.0854 [-0.0958, -0.0025] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
