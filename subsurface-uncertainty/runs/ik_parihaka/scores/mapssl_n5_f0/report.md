# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.256 | 3.086 | 0.248 | 0.807 | 0.08 | 119/266 | 30.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapssl): Brier 0.0775, ECE 0.0788, reservoir fraction 0.035.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 132 | 0.00 | 0.02 |
| 0.1-0.2 | 8 | 0.14 | 0.12 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 4 | 0.36 | 0.25 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 2 | 0.53 | 0.00 |
| 0.6-0.7 | 3 | 0.65 | 0.67 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.8-0.9 | 8 | 0.84 | 0.75 |
| 0.9-1.0 | 103 | 1.00 | 0.43 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0304 [-0.1862, +0.2876]
- lineament_between_candidate_and_nearest_well: +0.0642 [+0.0074, +0.1153] *

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik_mapssl minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0632 [-0.1868, +0.4008]
- lineament_between_candidate_and_nearest_well: +0.1460 [+0.0150, +0.1944] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
