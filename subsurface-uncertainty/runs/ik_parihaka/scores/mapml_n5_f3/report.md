# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.231 | 1.396 | 0.182 | 0.497 | 0.20 | 9/302 | 47.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapml): Brier 0.0447, ECE 0.0551, reservoir fraction 0.036.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 154 | 0.03 | 0.27 |
| 0.1-0.2 | 107 | 0.15 | 0.26 |
| 0.2-0.3 | 17 | 0.25 | 0.29 |
| 0.3-0.4 | 15 | 0.34 | 0.13 |
| 0.4-0.5 | 4 | 0.44 | 0.50 |
| 0.5-0.6 | 2 | 0.53 | 0.00 |
| 0.6-0.7 | 2 | 0.66 | 1.00 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0383 [-0.1617, +0.0811]
- lineament_between_candidate_and_nearest_well: +0.0103 [-0.0274, +0.1128]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**ik_mapml minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0001 [-0.0349, +0.0404]
- lineament_between_candidate_and_nearest_well: -0.0055 [-0.0319, +0.0083]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
