# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.113 | 0.388 | 0.194 | 0.935 | 0.98 | 83/330 | 14.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik40): Brier 0.0628, ECE 0.0428, reservoir fraction 0.101.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 13 | 0.06 | 0.00 |
| 0.1-0.2 | 104 | 0.16 | 0.04 |
| 0.2-0.3 | 67 | 0.25 | 0.09 |
| 0.3-0.4 | 63 | 0.34 | 0.16 |
| 0.4-0.5 | 17 | 0.44 | 0.71 |
| 0.5-0.6 | 26 | 0.52 | 0.96 |
| 0.6-0.7 | 27 | 0.66 | 1.00 |
| 0.7-0.8 | 8 | 0.75 | 1.00 |
| 0.8-0.9 | 5 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0032 [-0.0816, +0.0409]
- lineament_between_candidate_and_nearest_well: -0.0138 [-0.0326, +0.0077]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ik40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0423 [+0.0070, +0.0992] *
- lineament_between_candidate_and_nearest_well: -0.0218 [-0.0621, +0.0121]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
