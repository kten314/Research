# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.046 | 0.327 | 0.048 | 0.981 | 0.91 | 89/290 | 7.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.312 | 0.818 | 0.359 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.306 | 0.805 | 0.355 | 0.673 | 0.74 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapblk): Brier 0.0607, ECE 0.0629, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 189 | 0.00 | 0.00 |
| 0.1-0.2 | 3 | 0.19 | 0.00 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 8 | 0.35 | 0.00 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 7 | 0.54 | 0.14 |
| 0.6-0.7 | 6 | 0.67 | 0.67 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 15 | 0.86 | 0.73 |
| 0.9-1.0 | 57 | 1.00 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0000 [-0.0946, +0.0049]
- lineament_between_candidate_and_nearest_well: -0.0316 [-0.0627, +0.0000]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0474 [+0.0152, +0.0650] *
- lineament_between_candidate_and_nearest_well: +0.0172 [-0.0038, +0.0410]

**ik_mapblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0474 [-0.1213, -0.0152] *
- lineament_between_candidate_and_nearest_well: -0.0487 [-0.0678, -0.0015] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
