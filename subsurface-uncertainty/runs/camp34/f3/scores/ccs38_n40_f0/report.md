# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.134 | 0.562 | 0.132 | 0.905 | 0.71 | 128/338 | 28.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.333 | 0.863 | 0.394 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.322 | 0.840 | 0.390 | 0.849 | 0.66 | 338/338 | 104.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs38): Brier 0.0305, ECE 0.0303, reservoir fraction 0.037.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 146 | 0.02 | 0.01 |
| 0.1-0.2 | 36 | 0.15 | 0.08 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 21 | 0.35 | 0.14 |
| 0.4-0.5 | 5 | 0.44 | 0.60 |
| 0.5-0.6 | 14 | 0.52 | 0.14 |
| 0.6-0.7 | 15 | 0.67 | 0.40 |
| 0.7-0.8 | 15 | 0.75 | 0.53 |
| 0.8-0.9 | 33 | 0.84 | 0.48 |
| 0.9-1.0 | 46 | 0.99 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0212 [+0.0084, +0.0640] *
- lineament_between_candidate_and_nearest_well: +0.0273 [-0.0144, +0.0824]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0370 [+0.0232, +0.0541] *
- lineament_between_candidate_and_nearest_well: -0.0168 [-0.0330, -0.0005] *

**ccs38 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0158 [-0.0391, +0.0109]
- lineament_between_candidate_and_nearest_well: +0.0441 [-0.0067, +0.1102]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
