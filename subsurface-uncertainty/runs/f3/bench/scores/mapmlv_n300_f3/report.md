# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.089 | 0.315 | 0.063 | 0.934 | 0.92 | 102/330 | 24.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapmlv): Brier 0.0570, ECE 0.0462, reservoir fraction 0.101.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.04 | 0.01 |
| 0.1-0.2 | 80 | 0.14 | 0.17 |
| 0.2-0.3 | 9 | 0.25 | 0.33 |
| 0.3-0.4 | 8 | 0.34 | 0.50 |
| 0.4-0.5 | 10 | 0.44 | 0.20 |
| 0.5-0.6 | 17 | 0.54 | 0.24 |
| 0.6-0.7 | 14 | 0.67 | 0.79 |
| 0.7-0.8 | 6 | 0.75 | 1.00 |
| 0.8-0.9 | 15 | 0.83 | 0.80 |
| 0.9-1.0 | 40 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0189 [-0.0483, +0.0438]
- lineament_between_candidate_and_nearest_well: +0.0310 [+0.0130, +0.0608] *

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ik_mapmlv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0023 [-0.0747, +0.0622]
- lineament_between_candidate_and_nearest_well: +0.0164 [-0.0292, +0.0726]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
