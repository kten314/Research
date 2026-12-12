# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.169 | 0.541 | 0.198 | 0.892 | 0.84 | 173/334 | 42.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs37): Brier 0.0375, ECE 0.0398, reservoir fraction 0.058.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 94 | 0.03 | 0.00 |
| 0.1-0.2 | 28 | 0.15 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.29 |
| 0.3-0.4 | 32 | 0.34 | 0.19 |
| 0.4-0.5 | 14 | 0.44 | 0.29 |
| 0.5-0.6 | 24 | 0.53 | 0.29 |
| 0.6-0.7 | 40 | 0.65 | 0.20 |
| 0.7-0.8 | 13 | 0.75 | 0.00 |
| 0.8-0.9 | 19 | 0.84 | 0.21 |
| 0.9-1.0 | 63 | 0.99 | 0.89 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1076 [+0.0513, +0.1593] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0146, +0.0183]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ccs37 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0865 [+0.0005, +0.1906] *
- lineament_between_candidate_and_nearest_well: +0.0085 [-0.0453, +0.0213]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
