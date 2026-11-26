# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.088 | 0.459 | 0.109 | 0.914 | 0.71 | 78/348 | 32.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_maprecal): Brier 0.0309, ECE 0.0327, reservoir fraction 0.056.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 222 | 0.01 | 0.03 |
| 0.1-0.2 | 7 | 0.12 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 40 | 0.37 | 0.75 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |
| 0.6-0.7 | 25 | 0.62 | 0.04 |
| 0.9-1.0 | 50 | 1.00 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0019 [-0.0464, +0.0503]
- lineament_between_candidate_and_nearest_well: +0.0022 [-0.0092, +0.0375]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**ik_maprecal minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0643 [-0.0142, +0.1026]
- lineament_between_candidate_and_nearest_well: +0.0604 [+0.0067, +0.0961] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
