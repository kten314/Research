# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapgeo | 0.194 | 1.198 | 0.161 | 0.859 | 0.76 | 111/334 | 38.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapgeo): Brier 0.0577, ECE 0.0592, reservoir fraction 0.058.

Reliability (ik_mapgeo):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 123 | 0.00 | 0.02 |
| 0.1-0.2 | 10 | 0.15 | 0.10 |
| 0.2-0.3 | 15 | 0.25 | 0.07 |
| 0.3-0.4 | 75 | 0.31 | 0.33 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.56 | 0.00 |
| 0.6-0.7 | 2 | 0.66 | 0.00 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.8-0.9 | 6 | 0.85 | 0.00 |
| 0.9-1.0 | 97 | 0.99 | 0.60 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapgeo** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1122 [+0.0489, +0.1621] *
- lineament_between_candidate_and_nearest_well: +0.0015 [-0.0269, +0.0237]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ik_mapgeo minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0911 [+0.0022, +0.1960] *
- lineament_between_candidate_and_nearest_well: +0.0025 [-0.0356, +0.0100]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
