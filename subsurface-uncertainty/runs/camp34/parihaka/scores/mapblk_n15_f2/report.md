# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.109 | 0.308 | 0.119 | 0.916 | 0.69 | 70/273 | 26.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.288 | 0.500 | 0.13 | 273/273 | 82.4 | constant = well success rate |
| nearest | 0.267 | 0.727 | 0.288 | 0.723 | 0.38 | 273/273 | 82.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (ik_mapblk): Brier 0.0698, ECE 0.0750, reservoir fraction 0.035.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 138 | 0.00 | 0.00 |
| 0.1-0.2 | 8 | 0.13 | 0.00 |
| 0.2-0.3 | 19 | 0.25 | 0.00 |
| 0.3-0.4 | 38 | 0.37 | 0.66 |
| 0.4-0.5 | 20 | 0.44 | 0.25 |
| 0.5-0.6 | 49 | 0.50 | 0.73 |
| 0.6-0.7 | 1 | 0.62 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0396 [-0.0110, +0.1076]
- lineament_between_candidate_and_nearest_well: -0.0232 [-0.0488, +0.0158]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0046 [-0.0147, +0.0046]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0027, +0.0100]

**ik_mapblk minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0442 [-0.0140, +0.1223]
- lineament_between_candidate_and_nearest_well: -0.0250 [-0.0586, +0.0185]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
