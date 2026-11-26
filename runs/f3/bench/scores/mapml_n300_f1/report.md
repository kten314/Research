# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.158 | 1.060 | 0.187 | 0.877 | 0.66 | 135/334 | 27.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapml): Brier 0.0592, ECE 0.0604, reservoir fraction 0.058.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 28 | 0.05 | 0.00 |
| 0.1-0.2 | 79 | 0.16 | 0.04 |
| 0.2-0.3 | 39 | 0.25 | 0.03 |
| 0.3-0.4 | 53 | 0.34 | 0.08 |
| 0.4-0.5 | 14 | 0.44 | 0.29 |
| 0.5-0.6 | 19 | 0.54 | 0.47 |
| 0.6-0.7 | 16 | 0.65 | 0.50 |
| 0.7-0.8 | 8 | 0.75 | 0.62 |
| 0.8-0.9 | 14 | 0.83 | 0.86 |
| 0.9-1.0 | 64 | 0.98 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0739 [+0.0353, +0.0940] *
- lineament_between_candidate_and_nearest_well: +0.0122 [-0.0103, +0.0406]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ik_mapml minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0528 [-0.0042, +0.1259]
- lineament_between_candidate_and_nearest_well: +0.0133 [-0.0240, +0.0295]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
