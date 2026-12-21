# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.130 | 0.431 | 0.144 | 0.869 | 0.84 | 135/334 | 41.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.205 | 0.602 | 0.261 | 0.793 | 0.75 | 90/334 | 30.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ccs40): Brier 0.0318, ECE 0.0317, reservoir fraction 0.058.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 127 | 0.01 | 0.02 |
| 0.1-0.2 | 20 | 0.16 | 0.25 |
| 0.2-0.3 | 17 | 0.25 | 0.47 |
| 0.3-0.4 | 35 | 0.35 | 0.17 |
| 0.4-0.5 | 20 | 0.44 | 0.20 |
| 0.5-0.6 | 34 | 0.53 | 0.09 |
| 0.6-0.7 | 16 | 0.64 | 0.12 |
| 0.7-0.8 | 6 | 0.75 | 0.00 |
| 0.8-0.9 | 13 | 0.85 | 0.77 |
| 0.9-1.0 | 46 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0597 [-0.0485, +0.0976]
- lineament_between_candidate_and_nearest_well: -0.0024 [-0.0495, +0.0612]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0076 [-0.0578, +0.0363]
- lineament_between_candidate_and_nearest_well: +0.0139 [-0.0021, +0.0551]

**ccs40 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0521 [+0.0019, +0.1115] *
- lineament_between_candidate_and_nearest_well: -0.0163 [-0.0562, +0.0336]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
