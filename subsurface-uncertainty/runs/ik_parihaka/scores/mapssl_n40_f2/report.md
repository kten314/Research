# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.090 | 0.910 | 0.101 | 0.926 | 0.76 | 77/273 | 11.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapssl): Brier 0.0551, ECE 0.0581, reservoir fraction 0.035.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 162 | 0.00 | 0.02 |
| 0.1-0.2 | 9 | 0.17 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 16 | 0.32 | 0.25 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 2 | 0.56 | 1.00 |
| 0.6-0.7 | 6 | 0.65 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.84 | 0.57 |
| 0.9-1.0 | 59 | 1.00 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0706 [-0.0024, +0.1687]
- lineament_between_candidate_and_nearest_well: +0.0054 [-0.0125, +0.0212]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**ik_mapssl minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0544 [-0.0031, +0.1484]
- lineament_between_candidate_and_nearest_well: +0.0120 [-0.0148, +0.0324]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
