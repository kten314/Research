# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.170 | 1.139 | 0.141 | 0.700 | 0.28 | 0/266 | 34.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.436 | 1.101 | 0.515 | 0.500 | 0.00 | 266/266 | 83.2 | constant = well success rate |
| nearest | 0.431 | 1.090 | 0.511 | 0.440 | 0.13 | 266/266 | 83.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapblk): Brier 0.0453, ECE 0.0523, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 179 | 0.01 | 0.10 |
| 0.1-0.2 | 14 | 0.16 | 1.00 |
| 0.2-0.3 | 19 | 0.25 | 0.58 |
| 0.3-0.4 | 54 | 0.32 | 0.28 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0111 [-0.2684, +0.1583]
- lineament_between_candidate_and_nearest_well: -0.1543 [-0.1843, +0.0103]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0785, +0.2195]
- lineament_between_candidate_and_nearest_well: +0.0841 [-0.0001, +0.0990]

**ik_mapblk minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0099 [-0.4879, +0.2352]
- lineament_between_candidate_and_nearest_well: -0.2384 [-0.2832, +0.0104]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
