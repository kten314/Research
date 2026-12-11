# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.055 | 0.201 | 0.093 | 0.982 | 0.96 | 95/348 | 9.8 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (pfn25): Brier 0.0561, ECE 0.0561, reservoir fraction 0.056.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 199 | 0.04 | 0.01 |
| 0.1-0.2 | 31 | 0.15 | 0.13 |
| 0.2-0.3 | 15 | 0.24 | 0.07 |
| 0.3-0.4 | 8 | 0.33 | 0.12 |
| 0.4-0.5 | 12 | 0.45 | 0.25 |
| 0.5-0.6 | 18 | 0.54 | 0.83 |
| 0.6-0.7 | 22 | 0.63 | 0.91 |
| 0.7-0.8 | 14 | 0.75 | 1.00 |
| 0.8-0.9 | 19 | 0.85 | 1.00 |
| 0.9-1.0 | 10 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0038 [-0.0339, +0.0238]
- lineament_between_candidate_and_nearest_well: -0.0073 [-0.0201, +0.0214]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**pfn25 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0624 [-0.0096, +0.0877]
- lineament_between_candidate_and_nearest_well: +0.0509 [-0.0011, +0.0874]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
