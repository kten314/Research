# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.193 | 0.875 | 0.203 | 0.885 | 0.85 | 172/334 | 40.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0405, ECE 0.0417, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 116 | 0.01 | 0.00 |
| 0.1-0.2 | 23 | 0.15 | 0.04 |
| 0.2-0.3 | 8 | 0.25 | 0.38 |
| 0.3-0.4 | 15 | 0.33 | 0.13 |
| 0.4-0.5 | 13 | 0.44 | 0.23 |
| 0.5-0.6 | 17 | 0.54 | 0.41 |
| 0.6-0.7 | 21 | 0.66 | 0.33 |
| 0.7-0.8 | 13 | 0.75 | 0.23 |
| 0.8-0.9 | 28 | 0.84 | 0.11 |
| 0.9-1.0 | 80 | 0.99 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1305 [+0.0439, +0.2216] *
- lineament_between_candidate_and_nearest_well: +0.0033 [-0.0281, +0.0192]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1094 [-0.0005, +0.2525]
- lineament_between_candidate_and_nearest_well: +0.0043 [-0.0473, +0.0162]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
