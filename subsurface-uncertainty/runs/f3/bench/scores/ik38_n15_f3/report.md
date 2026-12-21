# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.117 | 0.396 | 0.196 | 0.932 | 1.00 | 79/330 | 14.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ik38): Brier 0.0638, ECE 0.0404, reservoir fraction 0.101.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 12 | 0.06 | 0.00 |
| 0.1-0.2 | 101 | 0.17 | 0.04 |
| 0.2-0.3 | 70 | 0.25 | 0.09 |
| 0.3-0.4 | 68 | 0.33 | 0.18 |
| 0.4-0.5 | 19 | 0.44 | 0.79 |
| 0.5-0.6 | 20 | 0.52 | 1.00 |
| 0.6-0.7 | 30 | 0.66 | 1.00 |
| 0.7-0.8 | 8 | 0.75 | 1.00 |
| 0.8-0.9 | 2 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0065 [-0.0877, +0.0396]
- lineament_between_candidate_and_nearest_well: -0.0112 [-0.0299, +0.0100]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ik38 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0390 [+0.0049, +0.0930] *
- lineament_between_candidate_and_nearest_well: -0.0192 [-0.0598, +0.0149]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
