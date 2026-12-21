# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.115 | 0.328 | 0.097 | 0.897 | 0.82 | 125/334 | 36.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik39): Brier 0.0287, ECE 0.0238, reservoir fraction 0.058.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 148 | 0.01 | 0.02 |
| 0.1-0.2 | 26 | 0.15 | 0.19 |
| 0.2-0.3 | 6 | 0.25 | 0.17 |
| 0.3-0.4 | 29 | 0.34 | 0.41 |
| 0.4-0.5 | 17 | 0.44 | 0.35 |
| 0.5-0.6 | 28 | 0.53 | 0.18 |
| 0.6-0.7 | 25 | 0.65 | 0.16 |
| 0.7-0.8 | 4 | 0.75 | 0.25 |
| 0.8-0.9 | 12 | 0.83 | 0.92 |
| 0.9-1.0 | 39 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0675 [+0.0352, +0.0867] *
- lineament_between_candidate_and_nearest_well: +0.0189 [-0.0101, +0.0502]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ik39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0464 [-0.0255, +0.1282]
- lineament_between_candidate_and_nearest_well: +0.0199 [-0.0066, +0.0410]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
