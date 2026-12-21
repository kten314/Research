# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.147 | 0.441 | 0.150 | 0.867 | 0.84 | 133/334 | 42.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs39): Brier 0.0354, ECE 0.0346, reservoir fraction 0.058.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 127 | 0.00 | 0.02 |
| 0.1-0.2 | 31 | 0.16 | 0.29 |
| 0.2-0.3 | 18 | 0.25 | 0.33 |
| 0.3-0.4 | 25 | 0.34 | 0.24 |
| 0.4-0.5 | 8 | 0.44 | 0.12 |
| 0.5-0.6 | 28 | 0.53 | 0.14 |
| 0.6-0.7 | 25 | 0.65 | 0.08 |
| 0.7-0.8 | 8 | 0.75 | 0.00 |
| 0.8-0.9 | 10 | 0.86 | 0.50 |
| 0.9-1.0 | 54 | 0.99 | 0.94 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0814 [-0.0022, +0.1110]
- lineament_between_candidate_and_nearest_well: -0.0116 [-0.0742, +0.0639]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ccs39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0737 [+0.0149, +0.1375] *
- lineament_between_candidate_and_nearest_well: -0.0255 [-0.0797, +0.0249]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
