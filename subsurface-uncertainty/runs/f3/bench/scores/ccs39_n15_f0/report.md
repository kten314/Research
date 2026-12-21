# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.090 | 0.348 | 0.054 | 0.908 | 0.76 | 79/338 | 20.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs39): Brier 0.0363, ECE 0.0352, reservoir fraction 0.037.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 153 | 0.01 | 0.03 |
| 0.1-0.2 | 66 | 0.16 | 0.12 |
| 0.2-0.3 | 14 | 0.25 | 0.07 |
| 0.3-0.4 | 26 | 0.33 | 0.23 |
| 0.4-0.5 | 6 | 0.44 | 0.50 |
| 0.5-0.6 | 12 | 0.52 | 0.33 |
| 0.6-0.7 | 8 | 0.66 | 0.50 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.84 | 0.62 |
| 0.9-1.0 | 36 | 0.97 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0166 [-0.0297, +0.0527]
- lineament_between_candidate_and_nearest_well: -0.0089 [-0.0410, +0.0259]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ccs39 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0311 [-0.0075, +0.0859]
- lineament_between_candidate_and_nearest_well: -0.0096 [-0.0419, +0.0159]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
