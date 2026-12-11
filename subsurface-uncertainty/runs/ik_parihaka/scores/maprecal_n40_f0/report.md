# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.051 | 0.250 | 0.091 | 0.989 | 0.94 | 71/266 | 5.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_maprecal): Brier 0.0333, ECE 0.0367, reservoir fraction 0.035.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 152 | 0.00 | 0.00 |
| 0.1-0.2 | 8 | 0.16 | 0.00 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 27 | 0.33 | 0.00 |
| 0.4-0.5 | 5 | 0.44 | 0.20 |
| 0.5-0.6 | 24 | 0.55 | 0.71 |
| 0.6-0.7 | 8 | 0.63 | 1.00 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.88 | 1.00 |
| 0.9-1.0 | 25 | 1.00 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0181 [-0.0045, +0.0595]
- lineament_between_candidate_and_nearest_well: -0.0140 [-0.0197, +0.0076]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**ik_maprecal minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0274 [-0.0074, +0.0959]
- lineament_between_candidate_and_nearest_well: +0.0097 [-0.0087, +0.0122]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
