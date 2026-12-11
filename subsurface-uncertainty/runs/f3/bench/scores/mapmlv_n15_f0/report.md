# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.086 | 0.428 | 0.105 | 0.941 | 0.85 | 85/338 | 16.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapmlv): Brier 0.0414, ECE 0.0438, reservoir fraction 0.037.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 95 | 0.04 | 0.00 |
| 0.1-0.2 | 92 | 0.16 | 0.03 |
| 0.2-0.3 | 25 | 0.25 | 0.08 |
| 0.3-0.4 | 41 | 0.34 | 0.22 |
| 0.4-0.5 | 12 | 0.44 | 0.33 |
| 0.5-0.6 | 15 | 0.53 | 0.60 |
| 0.6-0.7 | 6 | 0.65 | 1.00 |
| 0.7-0.8 | 2 | 0.75 | 1.00 |
| 0.8-0.9 | 25 | 0.84 | 0.92 |
| 0.9-1.0 | 25 | 0.97 | 0.80 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0197 [-0.0391, +0.0022]
- lineament_between_candidate_and_nearest_well: +0.0187 [+0.0057, +0.0324] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**ik_mapmlv minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0052 [-0.0298, +0.0348]
- lineament_between_candidate_and_nearest_well: +0.0180 [+0.0016, +0.0314] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
