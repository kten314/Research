# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.106 | 0.416 | 0.099 | 0.929 | 0.85 | 63/302 | 20.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs39): Brier 0.0442, ECE 0.0426, reservoir fraction 0.036.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 186 | 0.00 | 0.03 |
| 0.1-0.2 | 24 | 0.16 | 0.33 |
| 0.2-0.3 | 7 | 0.25 | 0.43 |
| 0.3-0.4 | 22 | 0.34 | 0.55 |
| 0.4-0.5 | 8 | 0.44 | 1.00 |
| 0.5-0.6 | 17 | 0.54 | 0.82 |
| 0.6-0.7 | 14 | 0.65 | 0.93 |
| 0.7-0.8 | 6 | 0.75 | 0.83 |
| 0.8-0.9 | 10 | 0.83 | 0.70 |
| 0.9-1.0 | 8 | 0.95 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0122 [-0.0966, +0.0428]
- lineament_between_candidate_and_nearest_well: -0.0064 [-0.0428, +0.0151]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**ccs39 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0027 [-0.0770, +0.0575]
- lineament_between_candidate_and_nearest_well: +0.0461 [+0.0002, +0.0583] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
