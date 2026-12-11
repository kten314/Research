# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.043 | 0.143 | 0.074 | 0.991 | 1.00 | 115/330 | 9.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs36): Brier 0.0413, ECE 0.0360, reservoir fraction 0.101.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 152 | 0.01 | 0.01 |
| 0.1-0.2 | 32 | 0.15 | 0.03 |
| 0.2-0.3 | 11 | 0.25 | 0.00 |
| 0.3-0.4 | 20 | 0.33 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 11 | 0.55 | 0.09 |
| 0.6-0.7 | 4 | 0.67 | 0.25 |
| 0.7-0.8 | 3 | 0.75 | 0.67 |
| 0.8-0.9 | 9 | 0.85 | 0.67 |
| 0.9-1.0 | 86 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0132 [-0.0515, +0.0065]
- lineament_between_candidate_and_nearest_well: -0.0039 [-0.0136, +0.0157]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**ccs36 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0080 [-0.1229, +0.0976]
- lineament_between_candidate_and_nearest_well: -0.0184 [-0.0536, +0.0263]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
