# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.137 | 0.604 | 0.186 | 0.906 | 0.98 | 167/330 | 39.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik39): Brier 0.0673, ECE 0.0604, reservoir fraction 0.101.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 86 | 0.03 | 0.07 |
| 0.1-0.2 | 35 | 0.15 | 0.06 |
| 0.2-0.3 | 18 | 0.25 | 0.06 |
| 0.3-0.4 | 24 | 0.35 | 0.08 |
| 0.4-0.5 | 18 | 0.44 | 0.11 |
| 0.5-0.6 | 30 | 0.53 | 0.03 |
| 0.6-0.7 | 24 | 0.64 | 0.04 |
| 0.7-0.8 | 4 | 0.75 | 0.25 |
| 0.8-0.9 | 9 | 0.87 | 0.33 |
| 0.9-1.0 | 82 | 0.99 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0260 [-0.0747, +0.1122]
- lineament_between_candidate_and_nearest_well: -0.0102 [-0.0182, +0.0109]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**ik39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0227 [-0.0816, +0.1318]
- lineament_between_candidate_and_nearest_well: -0.0115 [-0.0213, +0.0111]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
