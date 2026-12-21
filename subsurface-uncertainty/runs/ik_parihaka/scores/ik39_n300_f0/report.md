# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.035 | 0.130 | 0.063 | 0.990 | 0.94 | 75/266 | 6.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.172 | 0.527 | 0.032 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.153 | 0.479 | 0.125 | 0.907 | 0.68 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik39): Brier 0.0268, ECE 0.0263, reservoir fraction 0.035.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.01 | 0.00 |
| 0.1-0.2 | 14 | 0.15 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 7 | 0.33 | 0.00 |
| 0.4-0.5 | 7 | 0.44 | 0.00 |
| 0.5-0.6 | 5 | 0.51 | 0.00 |
| 0.6-0.7 | 2 | 0.69 | 1.00 |
| 0.7-0.8 | 11 | 0.75 | 0.82 |
| 0.8-0.9 | 27 | 0.85 | 0.93 |
| 0.9-1.0 | 23 | 0.96 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0013 [-0.0092, +0.0166]
- lineament_between_candidate_and_nearest_well: +0.0004 [-0.0031, +0.0120]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0234 [-0.0081, +0.0924]
- lineament_between_candidate_and_nearest_well: -0.0394 [-0.0624, -0.0001] *

**ik39 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0221 [-0.0790, +0.0081]
- lineament_between_candidate_and_nearest_well: +0.0398 [-0.0003, +0.0661]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
