# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.020 | 0.263 | 0.021 | 0.988 | 0.92 | 63/266 | 2.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.298 | 0.790 | 0.357 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.286 | 0.765 | 0.346 | 0.783 | 0.74 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapblk): Brier 0.0335, ECE 0.0349, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 201 | 0.00 | 0.00 |
| 0.3-0.4 | 2 | 0.31 | 0.00 |
| 0.9-1.0 | 63 | 1.00 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0125 [+0.0000, +0.0810]
- lineament_between_candidate_and_nearest_well: +0.0032 [-0.0059, +0.0109]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [+0.0095, +0.0335] *
- lineament_between_candidate_and_nearest_well: +0.0082 [-0.0001, +0.0231]

**ik_mapblk minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0066 [-0.0220, +0.0553]
- lineament_between_candidate_and_nearest_well: -0.0049 [-0.0205, +0.0088]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
