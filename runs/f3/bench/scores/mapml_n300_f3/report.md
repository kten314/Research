# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.105 | 0.431 | 0.040 | 0.888 | 0.92 | 100/330 | 26.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapml): Brier 0.0590, ECE 0.0471, reservoir fraction 0.101.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 149 | 0.04 | 0.07 |
| 0.1-0.2 | 64 | 0.14 | 0.12 |
| 0.2-0.3 | 4 | 0.25 | 0.25 |
| 0.3-0.4 | 13 | 0.33 | 0.46 |
| 0.4-0.5 | 10 | 0.44 | 0.20 |
| 0.5-0.6 | 16 | 0.54 | 0.44 |
| 0.6-0.7 | 17 | 0.64 | 0.65 |
| 0.7-0.8 | 7 | 0.75 | 0.71 |
| 0.8-0.9 | 11 | 0.84 | 0.82 |
| 0.9-1.0 | 39 | 1.00 | 0.97 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0261 [-0.0551, +0.0577]
- lineament_between_candidate_and_nearest_well: +0.0386 [+0.0177, +0.0734] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ik_mapml minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0049 [-0.0625, +0.0398]
- lineament_between_candidate_and_nearest_well: +0.0240 [-0.0163, +0.0796]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
