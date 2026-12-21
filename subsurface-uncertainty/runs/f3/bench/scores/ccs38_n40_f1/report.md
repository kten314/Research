# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.168 | 0.452 | 0.180 | 0.871 | 0.84 | 180/334 | 50.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs38): Brier 0.0406, ECE 0.0479, reservoir fraction 0.058.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 113 | 0.01 | 0.01 |
| 0.1-0.2 | 11 | 0.16 | 0.27 |
| 0.2-0.3 | 10 | 0.25 | 0.20 |
| 0.3-0.4 | 20 | 0.35 | 0.35 |
| 0.4-0.5 | 12 | 0.44 | 0.08 |
| 0.5-0.6 | 43 | 0.55 | 0.23 |
| 0.6-0.7 | 46 | 0.66 | 0.13 |
| 0.7-0.8 | 13 | 0.75 | 0.08 |
| 0.8-0.9 | 13 | 0.84 | 0.31 |
| 0.9-1.0 | 53 | 0.99 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1011 [+0.0399, +0.1197] *
- lineament_between_candidate_and_nearest_well: -0.0118 [-0.0630, +0.0712]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ccs38 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0935 [+0.0332, +0.1485] *
- lineament_between_candidate_and_nearest_well: -0.0257 [-0.0685, +0.0161]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
