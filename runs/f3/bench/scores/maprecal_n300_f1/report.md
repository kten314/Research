# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.142 | 0.412 | 0.124 | 0.882 | 0.84 | 96/334 | 32.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_maprecal): Brier 0.0463, ECE 0.0455, reservoir fraction 0.058.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 98 | 0.00 | 0.00 |
| 0.1-0.2 | 7 | 0.13 | 0.00 |
| 0.2-0.3 | 14 | 0.25 | 0.07 |
| 0.3-0.4 | 119 | 0.31 | 0.24 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.50 | 0.00 |
| 0.6-0.7 | 4 | 0.69 | 0.00 |
| 0.7-0.8 | 9 | 0.75 | 0.00 |
| 0.8-0.9 | 25 | 0.86 | 0.24 |
| 0.9-1.0 | 54 | 0.99 | 0.96 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0653 [+0.0299, +0.0729] *
- lineament_between_candidate_and_nearest_well: +0.0032 [-0.0190, +0.0327]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ik_maprecal minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0442 [-0.0014, +0.0977]
- lineament_between_candidate_and_nearest_well: +0.0042 [-0.0215, +0.0092]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
