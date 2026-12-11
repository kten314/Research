# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.133 | 0.506 | 0.157 | 0.930 | 0.80 | 27/302 | 36.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapblk): Brier 0.0547, ECE 0.0617, reservoir fraction 0.036.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 199 | 0.00 | 0.03 |
| 0.1-0.2 | 30 | 0.17 | 0.67 |
| 0.2-0.3 | 5 | 0.25 | 0.00 |
| 0.3-0.4 | 41 | 0.32 | 0.78 |
| 0.4-0.5 | 5 | 0.44 | 0.80 |
| 0.5-0.6 | 11 | 0.53 | 0.82 |
| 0.6-0.7 | 4 | 0.67 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.85 | 1.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0763 [-0.0052, +0.1480]
- lineament_between_candidate_and_nearest_well: -0.0131 [-0.0295, +0.0315]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**ik_mapblk minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0602 [-0.0116, +0.1222]
- lineament_between_candidate_and_nearest_well: -0.0048 [-0.0216, +0.0335]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
