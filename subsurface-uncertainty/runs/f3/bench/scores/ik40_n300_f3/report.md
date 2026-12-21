# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.036 | 0.133 | 0.066 | 0.992 | 1.00 | 105/330 | 7.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik40): Brier 0.0294, ECE 0.0189, reservoir fraction 0.101.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 151 | 0.02 | 0.00 |
| 0.1-0.2 | 40 | 0.15 | 0.03 |
| 0.2-0.3 | 15 | 0.25 | 0.07 |
| 0.3-0.4 | 19 | 0.35 | 0.11 |
| 0.4-0.5 | 12 | 0.44 | 0.25 |
| 0.5-0.6 | 7 | 0.51 | 0.57 |
| 0.6-0.7 | 9 | 0.63 | 1.00 |
| 0.9-1.0 | 77 | 1.00 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0137 [-0.0486, +0.0039]
- lineament_between_candidate_and_nearest_well: +0.0008 [-0.0037, +0.0188]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ik40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0075 [-0.1222, +0.0988]
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0450, +0.0270]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
