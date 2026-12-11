# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.249 | 1.311 | 0.300 | 0.879 | 1.00 | 202/330 | 52.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (cck35): Brier 0.0847, ECE 0.0791, reservoir fraction 0.101.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 82 | 0.03 | 0.09 |
| 0.1-0.2 | 21 | 0.14 | 0.05 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.34 | 0.12 |
| 0.4-0.5 | 9 | 0.44 | 0.00 |
| 0.5-0.6 | 12 | 0.54 | 0.00 |
| 0.6-0.7 | 28 | 0.66 | 0.04 |
| 0.7-0.8 | 8 | 0.75 | 0.12 |
| 0.8-0.9 | 31 | 0.84 | 0.10 |
| 0.9-1.0 | 114 | 0.99 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1287 [-0.0553, +0.2701]
- lineament_between_candidate_and_nearest_well: -0.0195 [-0.0470, +0.0325]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**cck35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1254 [-0.0620, +0.2897]
- lineament_between_candidate_and_nearest_well: -0.0207 [-0.0500, +0.0328]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
