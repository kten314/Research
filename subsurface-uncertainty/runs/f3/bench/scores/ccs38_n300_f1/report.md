# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.083 | 0.349 | 0.048 | 0.922 | 0.87 | 83/334 | 21.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs38): Brier 0.0250, ECE 0.0210, reservoir fraction 0.058.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 176 | 0.01 | 0.04 |
| 0.1-0.2 | 31 | 0.15 | 0.19 |
| 0.2-0.3 | 14 | 0.25 | 0.21 |
| 0.3-0.4 | 30 | 0.34 | 0.23 |
| 0.4-0.5 | 10 | 0.44 | 0.40 |
| 0.5-0.6 | 14 | 0.53 | 0.29 |
| 0.6-0.7 | 8 | 0.66 | 0.62 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |
| 0.9-1.0 | 47 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0358 [-0.0029, +0.0558]
- lineament_between_candidate_and_nearest_well: +0.0199 [-0.0083, +0.0624]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ccs38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0147 [-0.0382, +0.0528]
- lineament_between_candidate_and_nearest_well: +0.0210 [-0.0048, +0.0404]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
