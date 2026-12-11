# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.237 | 0.738 | 0.164 | 0.513 | 0.41 | 0/330 | 58.2 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (np19ap): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 130 | 0.07 | 0.32 |
| 0.1-0.2 | 143 | 0.14 | 0.23 |
| 0.2-0.3 | 51 | 0.24 | 0.41 |
| 0.3-0.4 | 6 | 0.33 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0376 [-0.1808, +0.1613]
- lineament_between_candidate_and_nearest_well: +0.0167 [-0.0515, +0.0729]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**np19ap minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0164 [-0.0859, +0.0502]
- lineament_between_candidate_and_nearest_well: +0.0021 [-0.0287, +0.0254]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
