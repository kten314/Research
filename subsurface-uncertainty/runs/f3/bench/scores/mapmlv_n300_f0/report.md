# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.083 | 0.510 | 0.098 | 0.933 | 0.85 | 87/338 | 16.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik_mapmlv): Brier 0.0322, ECE 0.0317, reservoir fraction 0.037.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 126 | 0.04 | 0.01 |
| 0.1-0.2 | 72 | 0.16 | 0.08 |
| 0.2-0.3 | 32 | 0.25 | 0.06 |
| 0.3-0.4 | 21 | 0.34 | 0.19 |
| 0.4-0.5 | 7 | 0.44 | 0.00 |
| 0.5-0.6 | 12 | 0.52 | 0.58 |
| 0.6-0.7 | 13 | 0.64 | 0.77 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 19 | 0.86 | 1.00 |
| 0.9-1.0 | 33 | 0.98 | 0.79 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0034 [-0.0221, +0.0415]
- lineament_between_candidate_and_nearest_well: +0.0329 [+0.0062, +0.0604] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ik_mapmlv minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0109 [+0.0047, +0.0438] *
- lineament_between_candidate_and_nearest_well: +0.0176 [-0.0163, +0.0282]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
