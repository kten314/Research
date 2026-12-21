# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.173 | 0.656 | 0.101 | 0.687 | 0.49 | 0/338 | 46.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs40): Brier 0.0312, ECE 0.0170, reservoir fraction 0.037.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 115 | 0.04 | 0.12 |
| 0.1-0.2 | 179 | 0.15 | 0.22 |
| 0.2-0.3 | 28 | 0.25 | 0.54 |
| 0.3-0.4 | 16 | 0.33 | 0.62 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0505 [-0.1134, +0.0716]
- lineament_between_candidate_and_nearest_well: +0.0655 [+0.0052, +0.1391] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**ccs40 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0116 [-0.0258, +0.0049]
- lineament_between_candidate_and_nearest_well: +0.0108 [+0.0001, +0.0205] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
