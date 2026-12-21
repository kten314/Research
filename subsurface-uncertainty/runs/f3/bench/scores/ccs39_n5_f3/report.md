# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.237 | 0.667 | 0.152 | 0.502 | 0.45 | 174/330 | 78.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs39): Brier 0.0882, ECE 0.0683, reservoir fraction 0.101.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 12 | 0.17 | 0.25 |
| 0.2-0.3 | 24 | 0.25 | 0.38 |
| 0.3-0.4 | 120 | 0.35 | 0.30 |
| 0.4-0.5 | 62 | 0.44 | 0.26 |
| 0.5-0.6 | 78 | 0.52 | 0.26 |
| 0.6-0.7 | 32 | 0.64 | 0.41 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0701 [-0.1004, -0.0296] *
- lineament_between_candidate_and_nearest_well: -0.0132 [-0.0290, +0.0085]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ccs39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0927 [-0.0712, +0.1296]
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0411, +0.0681]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
