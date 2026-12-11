# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.297 | 3.801 | 0.293 | 0.723 | 0.48 | 127/290 | 39.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.495 | 1.275 | 0.559 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.495 | 1.273 | 0.560 | 0.975 | 0.88 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (rk35): Brier 0.1208, ECE 0.1226, reservoir fraction 0.037.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 154 | 0.00 | 0.10 |
| 0.1-0.2 | 5 | 0.15 | 0.20 |
| 0.3-0.4 | 4 | 0.34 | 0.25 |
| 0.4-0.5 | 3 | 0.44 | 0.33 |
| 0.5-0.6 | 2 | 0.53 | 0.00 |
| 0.6-0.7 | 2 | 0.69 | 0.50 |
| 0.7-0.8 | 2 | 0.75 | 0.50 |
| 0.8-0.9 | 4 | 0.88 | 0.50 |
| 0.9-1.0 | 114 | 1.00 | 0.42 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0795 [-0.1088, +0.7953]
- lineament_between_candidate_and_nearest_well: -0.0084 [-0.0376, +0.0598]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2054 [+0.0001, +0.2236] *
- lineament_between_candidate_and_nearest_well: -0.0129 [-0.0160, +0.0071]

**rk35 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1259 [-0.2877, +0.7952]
- lineament_between_candidate_and_nearest_well: +0.0045 [-0.0447, +0.0598]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
