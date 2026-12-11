# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.161 | 0.547 | 0.180 | 0.827 | 0.76 | 140/338 | 44.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (cck35): Brier 0.0437, ECE 0.0476, reservoir fraction 0.037.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.03 | 0.06 |
| 0.1-0.2 | 82 | 0.15 | 0.10 |
| 0.2-0.3 | 28 | 0.25 | 0.18 |
| 0.3-0.4 | 37 | 0.34 | 0.11 |
| 0.4-0.5 | 13 | 0.44 | 0.00 |
| 0.5-0.6 | 28 | 0.52 | 0.07 |
| 0.6-0.7 | 28 | 0.66 | 0.11 |
| 0.7-0.8 | 14 | 0.75 | 0.43 |
| 0.8-0.9 | 21 | 0.85 | 0.67 |
| 0.9-1.0 | 36 | 0.97 | 0.92 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0731 [+0.0230, +0.1330] *
- lineament_between_candidate_and_nearest_well: -0.0269 [-0.0499, +0.0022]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**cck35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0876 [+0.0192, +0.1659] *
- lineament_between_candidate_and_nearest_well: -0.0275 [-0.0580, -0.0044] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
