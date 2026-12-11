# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.206 | 1.070 | 0.254 | 0.893 | 1.00 | 193/330 | 47.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0791, ECE 0.0755, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.02 | 0.07 |
| 0.1-0.2 | 17 | 0.15 | 0.12 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.35 | 0.00 |
| 0.4-0.5 | 6 | 0.44 | 0.00 |
| 0.5-0.6 | 22 | 0.52 | 0.14 |
| 0.6-0.7 | 28 | 0.65 | 0.04 |
| 0.7-0.8 | 19 | 0.75 | 0.05 |
| 0.8-0.9 | 20 | 0.83 | 0.05 |
| 0.9-1.0 | 98 | 1.00 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0935 [-0.0674, +0.2116]
- lineament_between_candidate_and_nearest_well: -0.0141 [-0.0339, +0.0277]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0902 [-0.0752, +0.2312]
- lineament_between_candidate_and_nearest_well: -0.0154 [-0.0369, +0.0279]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
