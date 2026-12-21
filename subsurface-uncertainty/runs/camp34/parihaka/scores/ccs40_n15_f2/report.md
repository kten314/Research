# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.167 | 0.554 | 0.125 | 0.807 | 0.38 | 139/273 | 29.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs40): Brier 0.0568, ECE 0.0617, reservoir fraction 0.035.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 111 | 0.01 | 0.00 |
| 0.1-0.2 | 18 | 0.13 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 2 | 0.34 | 0.50 |
| 0.4-0.5 | 10 | 0.44 | 0.40 |
| 0.5-0.6 | 28 | 0.54 | 0.54 |
| 0.6-0.7 | 47 | 0.65 | 0.55 |
| 0.7-0.8 | 21 | 0.75 | 0.38 |
| 0.8-0.9 | 18 | 0.83 | 0.28 |
| 0.9-1.0 | 15 | 0.96 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0325 [-0.0267, +0.0965]
- lineament_between_candidate_and_nearest_well: -0.0804 [-0.0971, -0.0018] *

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ccs40 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0371 [-0.0250, +0.1083]
- lineament_between_candidate_and_nearest_well: -0.0822 [-0.0970, -0.0002] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
