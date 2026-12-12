# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.150 | 0.526 | 0.205 | 0.911 | 0.71 | 150/338 | 33.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs37): Brier 0.0363, ECE 0.0436, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 38 | 0.03 | 0.00 |
| 0.1-0.2 | 71 | 0.16 | 0.00 |
| 0.2-0.3 | 39 | 0.25 | 0.03 |
| 0.3-0.4 | 40 | 0.35 | 0.10 |
| 0.4-0.5 | 13 | 0.44 | 0.23 |
| 0.5-0.6 | 26 | 0.53 | 0.19 |
| 0.6-0.7 | 27 | 0.66 | 0.41 |
| 0.7-0.8 | 17 | 0.75 | 0.41 |
| 0.8-0.9 | 30 | 0.84 | 0.53 |
| 0.9-1.0 | 37 | 0.98 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0102, +0.0828] *
- lineament_between_candidate_and_nearest_well: +0.0183 [-0.0154, +0.0592]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**ccs37 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0038 [-0.0264, +0.0297]
- lineament_between_candidate_and_nearest_well: +0.0351 [-0.0046, +0.0871]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
