# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapssl | 0.272 | 3.754 | 0.273 | 0.498 | 0.00 | 1/302 | 49.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapssl): Brier 0.0716, ECE 0.0719, reservoir fraction 0.036.

Reliability (ik_mapssl):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 301 | 0.00 | 0.27 |
| 0.5-0.6 | 1 | 0.50 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapssl** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0394 [-0.2064, +0.1151]
- lineament_between_candidate_and_nearest_well: +0.0166 [-0.0357, +0.1523]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**ik_mapssl minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0012 [-0.0052, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0008 [+0.0000, +0.0016]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
