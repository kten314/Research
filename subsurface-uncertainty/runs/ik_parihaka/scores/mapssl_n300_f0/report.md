# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.030 | 0.416 | 0.030 | 0.962 | 0.92 | 60/266 | 3.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapssl): Brier 0.0304, ECE 0.0307, reservoir fraction 0.035.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 206 | 0.00 | 0.01 |
| 0.9-1.0 | 60 | 1.00 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0017 [-0.0197, +0.0076]
- lineament_between_candidate_and_nearest_well: -0.0149 [-0.0232, +0.0000]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**ik_mapssl minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0251 [-0.0848, -0.0027] *
- lineament_between_candidate_and_nearest_well: +0.0245 [+0.0001, +0.0392] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
