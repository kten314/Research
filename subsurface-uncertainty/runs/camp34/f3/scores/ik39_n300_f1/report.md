# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.099 | 0.303 | 0.080 | 0.893 | 0.85 | 79/334 | 26.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (ik39): Brier 0.0259, ECE 0.0163, reservoir fraction 0.058.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 150 | 0.01 | 0.03 |
| 0.1-0.2 | 61 | 0.15 | 0.28 |
| 0.2-0.3 | 18 | 0.25 | 0.28 |
| 0.3-0.4 | 26 | 0.33 | 0.12 |
| 0.4-0.5 | 8 | 0.44 | 0.00 |
| 0.5-0.6 | 10 | 0.53 | 0.10 |
| 0.6-0.7 | 10 | 0.66 | 0.70 |
| 0.7-0.8 | 6 | 0.75 | 0.67 |
| 0.8-0.9 | 6 | 0.85 | 1.00 |
| 0.9-1.0 | 39 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0348 [-0.0309, +0.0502]
- lineament_between_candidate_and_nearest_well: -0.0017 [-0.0318, +0.0370]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**ik39 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0016 [-0.0733, +0.0238]
- lineament_between_candidate_and_nearest_well: +0.0060 [-0.0200, +0.0462]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
