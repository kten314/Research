# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.096 | 0.373 | 0.022 | 0.910 | 0.88 | 98/330 | 22.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapml): Brier 0.0653, ECE 0.0557, reservoir fraction 0.101.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 134 | 0.03 | 0.04 |
| 0.1-0.2 | 71 | 0.15 | 0.11 |
| 0.2-0.3 | 16 | 0.25 | 0.25 |
| 0.3-0.4 | 11 | 0.34 | 0.36 |
| 0.4-0.5 | 6 | 0.44 | 0.33 |
| 0.5-0.6 | 24 | 0.53 | 0.58 |
| 0.6-0.7 | 16 | 0.65 | 0.62 |
| 0.7-0.8 | 4 | 0.75 | 0.75 |
| 0.8-0.9 | 6 | 0.85 | 0.83 |
| 0.9-1.0 | 42 | 0.99 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0169 [-0.0370, +0.0219]
- lineament_between_candidate_and_nearest_well: +0.0217 [+0.0015, +0.0537] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ik_mapml minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0285 [-0.0184, +0.1134]
- lineament_between_candidate_and_nearest_well: +0.0137 [-0.0205, +0.0569]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
