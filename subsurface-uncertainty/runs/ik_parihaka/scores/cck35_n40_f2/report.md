# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.099 | 0.982 | 0.107 | 0.927 | 0.71 | 98/273 | 14.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (cck35): Brier 0.0570, ECE 0.0595, reservoir fraction 0.035.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 146 | 0.01 | 0.01 |
| 0.1-0.2 | 17 | 0.15 | 0.00 |
| 0.2-0.3 | 4 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.34 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.33 |
| 0.5-0.6 | 12 | 0.51 | 0.17 |
| 0.6-0.7 | 5 | 0.65 | 0.80 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.82 | 0.80 |
| 0.9-1.0 | 68 | 0.99 | 0.75 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0668 [+0.0005, +0.1551] *
- lineament_between_candidate_and_nearest_well: +0.0122 [-0.0096, +0.0215]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**cck35 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0507 [-0.0026, +0.1341]
- lineament_between_candidate_and_nearest_well: +0.0188 [-0.0004, +0.0344]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
