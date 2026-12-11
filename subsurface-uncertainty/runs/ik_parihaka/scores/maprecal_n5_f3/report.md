# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_maprecal | 0.146 | 0.666 | 0.149 | 0.891 | 0.78 | 36/302 | 33.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_maprecal): Brier 0.0540, ECE 0.0637, reservoir fraction 0.036.

Reliability (ik_maprecal):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 198 | 0.00 | 0.09 |
| 0.1-0.2 | 21 | 0.16 | 0.29 |
| 0.2-0.3 | 5 | 0.25 | 0.20 |
| 0.3-0.4 | 42 | 0.34 | 0.67 |
| 0.4-0.5 | 4 | 0.44 | 0.75 |
| 0.5-0.6 | 32 | 0.50 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_maprecal** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0302 [-0.0919, +0.0546]
- lineament_between_candidate_and_nearest_well: -0.0215 [-0.0417, +0.0609]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**ik_maprecal minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0080 [-0.0643, +0.1102]
- lineament_between_candidate_and_nearest_well: -0.0373 [-0.0883, +0.0010]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
