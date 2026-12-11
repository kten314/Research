# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.230 | 1.328 | 0.296 | 0.869 | 0.70 | 210/348 | 53.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.211 | 0.613 | 0.147 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.203 | 0.597 | 0.348 | 0.882 | 0.93 | 73/348 | 16.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (cck35): Brier 0.0521, ECE 0.0528, reservoir fraction 0.056.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 38 | 0.02 | 0.00 |
| 0.1-0.2 | 48 | 0.15 | 0.02 |
| 0.2-0.3 | 21 | 0.25 | 0.19 |
| 0.3-0.4 | 31 | 0.33 | 0.00 |
| 0.4-0.5 | 15 | 0.44 | 0.07 |
| 0.5-0.6 | 28 | 0.54 | 0.04 |
| 0.6-0.7 | 33 | 0.65 | 0.18 |
| 0.7-0.8 | 12 | 0.75 | 0.08 |
| 0.8-0.9 | 34 | 0.84 | 0.47 |
| 0.9-1.0 | 88 | 0.98 | 0.66 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0413 [+0.0044, +0.0722] *
- lineament_between_candidate_and_nearest_well: +0.0308 [-0.0055, +0.0387]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0153 [-0.0041, +0.0357]
- lineament_between_candidate_and_nearest_well: -0.0212 [-0.0267, +0.0072]

**cck35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0261 [-0.0142, +0.0750]
- lineament_between_candidate_and_nearest_well: +0.0520 [-0.0059, +0.0653]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
