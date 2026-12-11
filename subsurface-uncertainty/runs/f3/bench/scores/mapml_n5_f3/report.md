# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapml | 0.124 | 1.214 | 0.108 | 0.844 | 0.82 | 69/330 | 28.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik_mapml): Brier 0.0721, ECE 0.0688, reservoir fraction 0.101.

Reliability (ik_mapml):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 221 | 0.00 | 0.10 |
| 0.3-0.4 | 40 | 0.38 | 0.45 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 5 | 0.56 | 0.20 |
| 0.6-0.7 | 3 | 0.62 | 0.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.9-1.0 | 55 | 0.99 | 0.91 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapml** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0605 [-0.1109, +0.0736]
- lineament_between_candidate_and_nearest_well: +0.0298 [-0.0216, +0.0901]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ik_mapml minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1023 [+0.0027, +0.1853] *
- lineament_between_candidate_and_nearest_well: +0.0440 [-0.0316, +0.1104]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
