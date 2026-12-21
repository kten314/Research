# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.151 | 0.856 | 0.127 | 0.822 | 0.59 | 83/338 | 35.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs40): Brier 0.0286, ECE 0.0226, reservoir fraction 0.037.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 228 | 0.00 | 0.09 |
| 0.1-0.2 | 12 | 0.15 | 0.42 |
| 0.2-0.3 | 2 | 0.25 | 0.50 |
| 0.3-0.4 | 13 | 0.35 | 0.54 |
| 0.4-0.5 | 4 | 0.44 | 0.25 |
| 0.5-0.6 | 13 | 0.53 | 0.46 |
| 0.6-0.7 | 15 | 0.65 | 0.47 |
| 0.7-0.8 | 12 | 0.75 | 0.58 |
| 0.8-0.9 | 21 | 0.84 | 0.52 |
| 0.9-1.0 | 18 | 0.98 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0056 [-0.0510, +0.0599]
- lineament_between_candidate_and_nearest_well: +0.0419 [-0.0073, +0.1102]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**ccs40 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0427 [-0.0999, +0.0362]
- lineament_between_candidate_and_nearest_well: +0.0587 [+0.0026, +0.1382] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
