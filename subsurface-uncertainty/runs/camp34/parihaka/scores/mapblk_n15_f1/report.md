# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.188 | 1.853 | 0.196 | 0.699 | 0.57 | 0/290 | 42.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ik_mapblk): Brier 0.0531, ECE 0.0555, reservoir fraction 0.037.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 223 | 0.00 | 0.17 |
| 0.1-0.2 | 39 | 0.15 | 0.13 |
| 0.2-0.3 | 10 | 0.25 | 1.00 |
| 0.3-0.4 | 18 | 0.35 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0653 [-0.1465, +0.0532]
- lineament_between_candidate_and_nearest_well: -0.1372 [-0.2433, +0.0024]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**ik_mapblk minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0668 [-0.1486, +0.0489]
- lineament_between_candidate_and_nearest_well: -0.1443 [-0.2559, +0.0030]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
