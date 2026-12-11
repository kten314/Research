# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.168 | 1.157 | 0.153 | 0.844 | 0.85 | 99/334 | 32.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik_mapssl): Brier 0.0395, ECE 0.0377, reservoir fraction 0.058.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.01 | 0.08 |
| 0.1-0.2 | 12 | 0.16 | 0.08 |
| 0.2-0.3 | 33 | 0.25 | 0.18 |
| 0.3-0.4 | 28 | 0.32 | 0.29 |
| 0.5-0.6 | 3 | 0.52 | 0.00 |
| 0.6-0.7 | 4 | 0.67 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 0.00 |
| 0.8-0.9 | 3 | 0.88 | 0.00 |
| 0.9-1.0 | 86 | 0.99 | 0.69 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0963 [+0.0546, +0.1190] *
- lineament_between_candidate_and_nearest_well: +0.0183 [-0.0114, +0.0535]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**ik_mapssl minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0752 [+0.0086, +0.1557] *
- lineament_between_candidate_and_nearest_well: +0.0193 [-0.0078, +0.0433]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
