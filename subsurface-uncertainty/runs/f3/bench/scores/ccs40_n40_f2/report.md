# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.042 | 0.351 | 0.062 | 0.958 | 1.00 | 73/348 | 9.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.192 | 0.574 | 0.053 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.182 | 0.547 | 0.219 | 0.789 | 0.87 | 0/348 | 52.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ccs40): Brier 0.0208, ECE 0.0098, reservoir fraction 0.056.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 259 | 0.00 | 0.03 |
| 0.1-0.2 | 10 | 0.15 | 0.40 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 5 | 0.36 | 0.80 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 3 | 0.50 | 1.00 |
| 0.6-0.7 | 6 | 0.66 | 1.00 |
| 0.7-0.8 | 9 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.85 | 1.00 |
| 0.9-1.0 | 36 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0102 [-0.0374, +0.0006]
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0326, +0.0317]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0662 [-0.1040, +0.0017]
- lineament_between_candidate_and_nearest_well: -0.0581 [-0.1053, +0.0197]

**ccs40 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0560 [-0.0165, +0.0896]
- lineament_between_candidate_and_nearest_well: +0.0443 [+0.0001, +0.0794] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
