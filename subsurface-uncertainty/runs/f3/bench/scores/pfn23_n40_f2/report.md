# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.040 | 0.160 | 0.075 | 0.986 | 1.00 | 87/348 | 6.6 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn23): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 204 | 0.03 | 0.01 |
| 0.1-0.2 | 33 | 0.14 | 0.09 |
| 0.2-0.3 | 12 | 0.25 | 0.17 |
| 0.3-0.4 | 12 | 0.35 | 0.00 |
| 0.4-0.5 | 5 | 0.47 | 0.20 |
| 0.5-0.6 | 6 | 0.55 | 0.83 |
| 0.6-0.7 | 13 | 0.65 | 0.92 |
| 0.7-0.8 | 15 | 0.76 | 1.00 |
| 0.8-0.9 | 29 | 0.85 | 1.00 |
| 0.9-1.0 | 19 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0048 [-0.0342, +0.0144]
- lineament_between_candidate_and_nearest_well: -0.0040 [-0.0160, +0.0181]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**pfn23 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0614 [-0.0126, +0.0896]
- lineament_between_candidate_and_nearest_well: +0.0541 [-0.0061, +0.0938]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
