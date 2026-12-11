# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.287 | 1.874 | 0.316 | 0.839 | 0.61 | 211/334 | 51.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs36): Brier 0.0536, ECE 0.0564, reservoir fraction 0.058.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 90 | 0.01 | 0.00 |
| 0.1-0.2 | 15 | 0.15 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.35 | 0.18 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 14 | 0.54 | 0.21 |
| 0.6-0.7 | 20 | 0.66 | 0.40 |
| 0.7-0.8 | 16 | 0.75 | 0.19 |
| 0.8-0.9 | 40 | 0.85 | 0.23 |
| 0.9-1.0 | 117 | 0.99 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2252 [+0.0969, +0.2901] *
- lineament_between_candidate_and_nearest_well: -0.0364 [-0.0928, +0.1026]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ccs36 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2175 [+0.0674, +0.3422] *
- lineament_between_candidate_and_nearest_well: -0.0503 [-0.0983, +0.0475]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
