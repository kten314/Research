# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.074 | 0.284 | 0.174 | 0.983 | 1.00 | 115/330 | 13.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs39): Brier 0.0539, ECE 0.0247, reservoir fraction 0.101.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 39 | 0.05 | 0.00 |
| 0.1-0.2 | 86 | 0.16 | 0.00 |
| 0.2-0.3 | 41 | 0.25 | 0.02 |
| 0.3-0.4 | 49 | 0.33 | 0.10 |
| 0.4-0.5 | 15 | 0.44 | 0.13 |
| 0.5-0.6 | 20 | 0.53 | 0.45 |
| 0.6-0.7 | 17 | 0.67 | 1.00 |
| 0.7-0.8 | 14 | 0.75 | 1.00 |
| 0.8-0.9 | 35 | 0.85 | 1.00 |
| 0.9-1.0 | 14 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0035 [-0.0462, +0.0177]
- lineament_between_candidate_and_nearest_well: -0.0098 [-0.0204, +0.0083]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ccs39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0490 [-0.0110, +0.1223]
- lineament_between_candidate_and_nearest_well: -0.0178 [-0.0670, +0.0241]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
