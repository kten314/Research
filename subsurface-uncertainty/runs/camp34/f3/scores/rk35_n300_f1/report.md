# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.196 | 1.484 | 0.182 | 0.830 | 0.64 | 115/334 | 40.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.303 | 0.801 | 0.333 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.282 | 0.757 | 0.355 | 0.722 | 0.58 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (rk35): Brier 0.0420, ECE 0.0429, reservoir fraction 0.058.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 112 | 0.00 | 0.02 |
| 0.1-0.2 | 5 | 0.15 | 0.20 |
| 0.2-0.3 | 2 | 0.25 | 0.50 |
| 0.3-0.4 | 100 | 0.36 | 0.25 |
| 0.4-0.5 | 4 | 0.44 | 0.00 |
| 0.5-0.6 | 8 | 0.50 | 0.00 |
| 0.6-0.7 | 5 | 0.68 | 0.00 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.8-0.9 | 5 | 0.86 | 0.00 |
| 0.9-1.0 | 91 | 1.00 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1317 [+0.0438, +0.1894] *
- lineament_between_candidate_and_nearest_well: -0.0837 [-0.1517, +0.0251]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0332 [+0.0164, +0.0475] *
- lineament_between_candidate_and_nearest_well: -0.0076 [-0.0243, -0.0004] *

**rk35 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0986 [+0.0196, +0.1491] *
- lineament_between_candidate_and_nearest_well: -0.0761 [-0.1388, +0.0256]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
