# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.239 | 1.363 | 0.298 | 0.871 | 1.00 | 203/330 | 52.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik38): Brier 0.0773, ECE 0.0749, reservoir fraction 0.101.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 59 | 0.03 | 0.10 |
| 0.1-0.2 | 45 | 0.15 | 0.07 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 16 | 0.34 | 0.06 |
| 0.4-0.5 | 9 | 0.44 | 0.00 |
| 0.5-0.6 | 13 | 0.54 | 0.08 |
| 0.6-0.7 | 30 | 0.66 | 0.07 |
| 0.7-0.8 | 20 | 0.75 | 0.05 |
| 0.8-0.9 | 30 | 0.83 | 0.03 |
| 0.9-1.0 | 101 | 1.00 | 0.81 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1068 [-0.0653, +0.2364]
- lineament_between_candidate_and_nearest_well: -0.0235 [-0.0468, +0.0125]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**ik38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1035 [-0.0720, +0.2560]
- lineament_between_candidate_and_nearest_well: -0.0248 [-0.0498, +0.0128]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
