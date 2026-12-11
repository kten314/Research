# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.098 | 0.606 | 0.119 | 0.905 | 0.74 | 61/266 | 15.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapmlv): Brier 0.0516, ECE 0.0597, reservoir fraction 0.035.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 100 | 0.02 | 0.03 |
| 0.1-0.2 | 70 | 0.15 | 0.00 |
| 0.2-0.3 | 16 | 0.25 | 0.00 |
| 0.3-0.4 | 19 | 0.33 | 0.58 |
| 0.4-0.5 | 5 | 0.44 | 0.80 |
| 0.5-0.6 | 9 | 0.53 | 0.67 |
| 0.6-0.7 | 7 | 0.64 | 0.57 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 16 | 0.83 | 0.75 |
| 0.9-1.0 | 18 | 0.98 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0260 [-0.0115, +0.0804]
- lineament_between_candidate_and_nearest_well: -0.0530 [-0.0551, +0.0025]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik_mapmlv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1196 [+0.0063, +0.2049] *
- lineament_between_candidate_and_nearest_well: +0.0288 [-0.0181, +0.0450]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
