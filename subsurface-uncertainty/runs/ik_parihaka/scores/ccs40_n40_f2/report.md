# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.079 | 0.323 | 0.065 | 0.934 | 0.75 | 76/273 | 12.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ccs40): Brier 0.0464, ECE 0.0452, reservoir fraction 0.035.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 175 | 0.01 | 0.01 |
| 0.1-0.2 | 13 | 0.14 | 0.08 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 6 | 0.34 | 0.83 |
| 0.4-0.5 | 2 | 0.44 | 1.00 |
| 0.5-0.6 | 3 | 0.52 | 0.67 |
| 0.6-0.7 | 6 | 0.69 | 1.00 |
| 0.7-0.8 | 5 | 0.75 | 0.80 |
| 0.8-0.9 | 35 | 0.85 | 0.66 |
| 0.9-1.0 | 25 | 0.95 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [-0.0356, +0.1282]
- lineament_between_candidate_and_nearest_well: +0.0108 [-0.0101, +0.0255]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**ccs40 minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0230 [-0.0031, +0.1083]
- lineament_between_candidate_and_nearest_well: +0.0174 [-0.0005, +0.0327]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
