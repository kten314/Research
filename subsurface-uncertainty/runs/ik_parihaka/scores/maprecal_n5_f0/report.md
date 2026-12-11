# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.184 | 0.517 | 0.132 | 0.653 | 0.25 | 133/266 | 49.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_maprecal): Brier 0.0565, ECE 0.0693, reservoir fraction 0.035.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 58 | 0.00 | 0.00 |
| 0.1-0.2 | 4 | 0.16 | 0.00 |
| 0.2-0.3 | 9 | 0.25 | 0.00 |
| 0.3-0.4 | 62 | 0.35 | 0.31 |
| 0.4-0.5 | 41 | 0.44 | 0.39 |
| 0.5-0.6 | 79 | 0.54 | 0.25 |
| 0.6-0.7 | 13 | 0.62 | 0.23 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0563 [+0.0074, +0.1136] *
- lineament_between_candidate_and_nearest_well: -0.0452 [-0.0515, +0.0327]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik_maprecal minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1499 [+0.0902, +0.2170] *
- lineament_between_candidate_and_nearest_well: +0.0367 [-0.0242, +0.0490]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
