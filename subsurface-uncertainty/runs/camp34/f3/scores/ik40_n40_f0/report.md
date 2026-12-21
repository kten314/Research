# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.091 | 0.491 | 0.063 | 0.878 | 0.78 | 50/338 | 18.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik40): Brier 0.0189, ECE 0.0117, reservoir fraction 0.037.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.02 | 0.07 |
| 0.1-0.2 | 62 | 0.15 | 0.15 |
| 0.2-0.3 | 16 | 0.25 | 0.25 |
| 0.3-0.4 | 9 | 0.33 | 0.33 |
| 0.4-0.5 | 8 | 0.44 | 0.75 |
| 0.5-0.6 | 3 | 0.52 | 1.00 |
| 0.6-0.7 | 11 | 0.66 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 1.00 |
| 0.8-0.9 | 14 | 0.83 | 1.00 |
| 0.9-1.0 | 9 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0569 [-0.1451, +0.0373]
- lineament_between_candidate_and_nearest_well: +0.0391 [-0.0032, +0.1085]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**ik40 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0939 [-0.1982, +0.0136]
- lineament_between_candidate_and_nearest_well: +0.0559 [+0.0031, +0.1365] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
