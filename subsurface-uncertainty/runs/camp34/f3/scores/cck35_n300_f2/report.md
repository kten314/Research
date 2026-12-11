# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.030 | 0.191 | 0.045 | 0.966 | 0.99 | 84/348 | 5.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.259 | 0.710 | 0.264 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.226 | 0.645 | 0.264 | 0.889 | 0.94 | 336/348 | 99.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (cck35): Brier 0.0220, ECE 0.0165, reservoir fraction 0.056.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 189 | 0.04 | 0.02 |
| 0.1-0.2 | 71 | 0.15 | 0.03 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 3 | 0.33 | 0.33 |
| 0.5-0.6 | 4 | 0.53 | 0.50 |
| 0.6-0.7 | 6 | 0.66 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.84 | 0.80 |
| 0.9-1.0 | 67 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0040 [-0.0108, +0.0036]
- lineament_between_candidate_and_nearest_well: +0.0059 [-0.0166, +0.0311]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0293 [+0.0225, +0.0338] *
- lineament_between_candidate_and_nearest_well: +0.0005 [-0.0040, +0.0056]

**cck35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0333 [-0.0372, -0.0235] *
- lineament_between_candidate_and_nearest_well: +0.0053 [-0.0164, +0.0259]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
