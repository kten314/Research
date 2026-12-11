# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.092 | 0.329 | 0.051 | 0.926 | 0.92 | 102/330 | 24.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapmlv): Brier 0.0650, ECE 0.0552, reservoir fraction 0.101.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 109 | 0.05 | 0.01 |
| 0.1-0.2 | 93 | 0.14 | 0.13 |
| 0.2-0.3 | 15 | 0.25 | 0.33 |
| 0.3-0.4 | 11 | 0.35 | 0.36 |
| 0.4-0.5 | 8 | 0.44 | 0.25 |
| 0.5-0.6 | 19 | 0.54 | 0.26 |
| 0.6-0.7 | 14 | 0.66 | 0.79 |
| 0.7-0.8 | 8 | 0.75 | 0.88 |
| 0.8-0.9 | 14 | 0.83 | 0.79 |
| 0.9-1.0 | 39 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0131 [-0.0301, +0.0285]
- lineament_between_candidate_and_nearest_well: +0.0210 [+0.0040, +0.0462] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ik_mapmlv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0324 [-0.0187, +0.1236]
- lineament_between_candidate_and_nearest_well: +0.0130 [-0.0274, +0.0550]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
