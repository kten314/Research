# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapgeo | 0.038 | 0.375 | 0.055 | 0.948 | 0.99 | 91/348 | 8.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapgeo): Brier 0.0229, ECE 0.0205, reservoir fraction 0.056.

Reliability (ik_mapgeo):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 222 | 0.01 | 0.03 |
| 0.1-0.2 | 12 | 0.16 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 16 | 0.32 | 0.00 |
| 0.4-0.5 | 5 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.51 | 0.40 |
| 0.6-0.7 | 2 | 0.62 | 0.50 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.9-1.0 | 77 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapgeo** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0027 [-0.0271, +0.0228]
- lineament_between_candidate_and_nearest_well: +0.0076 [-0.0281, +0.0416]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**ik_mapgeo minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0037 [-0.1005, +0.0580]
- lineament_between_candidate_and_nearest_well: +0.0077 [-0.0574, +0.0381]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
