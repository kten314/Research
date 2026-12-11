# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapgeo | 0.190 | 1.114 | 0.201 | 0.839 | 0.78 | 137/338 | 40.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapgeo): Brier 0.0469, ECE 0.0511, reservoir fraction 0.037.

Reliability (ik_mapgeo):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 111 | 0.00 | 0.04 |
| 0.1-0.2 | 50 | 0.15 | 0.20 |
| 0.2-0.3 | 15 | 0.25 | 0.07 |
| 0.3-0.4 | 25 | 0.36 | 0.08 |
| 0.4-0.5 | 22 | 0.44 | 0.05 |
| 0.5-0.6 | 11 | 0.52 | 0.45 |
| 0.6-0.7 | 8 | 0.67 | 0.12 |
| 0.7-0.8 | 4 | 0.75 | 0.00 |
| 0.8-0.9 | 9 | 0.85 | 0.00 |
| 0.9-1.0 | 83 | 0.99 | 0.65 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapgeo** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1084 [+0.0049, +0.1996] *
- lineament_between_candidate_and_nearest_well: +0.0016 [-0.0665, +0.0685]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik_mapgeo minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1226 [+0.0079, +0.2205] *
- lineament_between_candidate_and_nearest_well: -0.0137 [-0.0598, +0.0314]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
