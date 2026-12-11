# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.081 | 0.441 | 0.130 | 0.960 | 1.00 | 147/330 | 24.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.729 | 0.246 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.247 | 0.686 | 0.258 | 0.928 | 0.88 | 327/330 | 92.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (rk35): Brier 0.0368, ECE 0.0327, reservoir fraction 0.101.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 131 | 0.01 | 0.03 |
| 0.1-0.2 | 23 | 0.16 | 0.00 |
| 0.2-0.3 | 6 | 0.25 | 0.00 |
| 0.3-0.4 | 23 | 0.32 | 0.00 |
| 0.4-0.5 | 21 | 0.44 | 0.00 |
| 0.5-0.6 | 12 | 0.52 | 0.08 |
| 0.6-0.7 | 28 | 0.68 | 0.32 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 1 | 0.81 | 1.00 |
| 0.9-1.0 | 83 | 1.00 | 0.98 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0232 [-0.0115, +0.0529]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0129, +0.0168]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0287 [+0.0152, +0.0391] *
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0056, +0.0109]

**rk35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0055 [-0.0359, +0.0168]
- lineament_between_candidate_and_nearest_well: -0.0027 [-0.0150, +0.0131]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
