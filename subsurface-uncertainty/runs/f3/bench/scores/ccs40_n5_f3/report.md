# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.223 | 0.794 | 0.089 | 0.486 | 0.36 | 13/330 | 58.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs40): Brier 0.0841, ECE 0.0540, reservoir fraction 0.101.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 21 | 0.05 | 0.48 |
| 0.1-0.2 | 127 | 0.16 | 0.28 |
| 0.2-0.3 | 79 | 0.25 | 0.27 |
| 0.3-0.4 | 90 | 0.33 | 0.29 |
| 0.4-0.5 | 10 | 0.44 | 0.40 |
| 0.5-0.6 | 3 | 0.52 | 0.33 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1626 [-0.2074, +0.0067]
- lineament_between_candidate_and_nearest_well: +0.0154 [-0.0343, +0.0704]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**ccs40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0002 [-0.0172, +0.0297]
- lineament_between_candidate_and_nearest_well: +0.0296 [-0.0070, +0.0615]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
