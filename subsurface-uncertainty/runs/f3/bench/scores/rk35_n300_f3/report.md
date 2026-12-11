# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.085 | 0.314 | 0.159 | 0.980 | 1.00 | 193/330 | 40.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (rk35): Brier 0.0383, ECE 0.0371, reservoir fraction 0.101.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 118 | 0.00 | 0.02 |
| 0.1-0.2 | 9 | 0.16 | 0.00 |
| 0.3-0.4 | 10 | 0.36 | 0.00 |
| 0.4-0.5 | 33 | 0.44 | 0.00 |
| 0.5-0.6 | 71 | 0.51 | 0.08 |
| 0.6-0.7 | 2 | 0.66 | 1.00 |
| 0.8-0.9 | 3 | 0.85 | 1.00 |
| 0.9-1.0 | 84 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0501 [-0.0072, +0.0763]
- lineament_between_candidate_and_nearest_well: -0.0051 [-0.0160, +0.0149]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**rk35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0713 [-0.1223, +0.1685]
- lineament_between_candidate_and_nearest_well: -0.0197 [-0.0494, +0.0254]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
