# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.067 | 0.263 | 0.158 | 0.984 | 1.00 | 113/330 | 12.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs40): Brier 0.0490, ECE 0.0304, reservoir fraction 0.101.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 50 | 0.04 | 0.00 |
| 0.1-0.2 | 96 | 0.16 | 0.00 |
| 0.2-0.3 | 36 | 0.25 | 0.06 |
| 0.3-0.4 | 35 | 0.33 | 0.11 |
| 0.4-0.5 | 15 | 0.44 | 0.13 |
| 0.5-0.6 | 15 | 0.53 | 0.47 |
| 0.6-0.7 | 16 | 0.66 | 0.94 |
| 0.7-0.8 | 17 | 0.75 | 1.00 |
| 0.8-0.9 | 35 | 0.84 | 1.00 |
| 0.9-1.0 | 15 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0025 [-0.0495, +0.0164]
- lineament_between_candidate_and_nearest_well: -0.0108 [-0.0202, +0.0080]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ccs40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0480 [-0.0117, +0.1196]
- lineament_between_candidate_and_nearest_well: -0.0188 [-0.0676, +0.0235]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
