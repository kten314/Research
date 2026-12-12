# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.252 | 0.697 | 0.243 | 0.504 | 0.24 | 235/338 | 83.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs37): Brier 0.0496, ECE 0.0621, reservoir fraction 0.037.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 12 | 0.18 | 0.00 |
| 0.2-0.3 | 16 | 0.25 | 0.19 |
| 0.3-0.4 | 75 | 0.35 | 0.24 |
| 0.4-0.5 | 58 | 0.44 | 0.31 |
| 0.5-0.6 | 116 | 0.53 | 0.25 |
| 0.6-0.7 | 50 | 0.65 | 0.16 |
| 0.7-0.8 | 10 | 0.75 | 0.20 |
| 0.8-0.9 | 1 | 0.81 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0139, +0.0486] *
- lineament_between_candidate_and_nearest_well: -0.0180 [-0.0422, +0.0103]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**ccs37 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0796 [-0.0291, +0.1205]
- lineament_between_candidate_and_nearest_well: -0.0727 [-0.1154, -0.0367] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
