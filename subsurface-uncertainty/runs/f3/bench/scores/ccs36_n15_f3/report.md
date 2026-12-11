# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.201 | 0.795 | 0.300 | 0.944 | 0.91 | 208/330 | 45.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0721, ECE 0.0630, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 12 | 0.05 | 0.00 |
| 0.1-0.2 | 44 | 0.16 | 0.00 |
| 0.2-0.3 | 30 | 0.25 | 0.03 |
| 0.3-0.4 | 36 | 0.34 | 0.00 |
| 0.4-0.5 | 13 | 0.44 | 0.00 |
| 0.5-0.6 | 35 | 0.52 | 0.06 |
| 0.6-0.7 | 16 | 0.66 | 0.06 |
| 0.7-0.8 | 8 | 0.75 | 0.25 |
| 0.8-0.9 | 42 | 0.85 | 0.33 |
| 0.9-1.0 | 94 | 0.98 | 0.82 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0832 [+0.0086, +0.2141] *
- lineament_between_candidate_and_nearest_well: -0.0351 [-0.0616, +0.0178]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1287 [-0.0210, +0.3024]
- lineament_between_candidate_and_nearest_well: -0.0431 [-0.0947, +0.0275]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
