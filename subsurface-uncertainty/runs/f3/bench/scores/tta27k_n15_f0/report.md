# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27k | 0.135 | 0.397 | 0.164 | 0.899 | 0.76 | 153/338 | 41.0 | tta27k: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (tta27k): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (tta27k):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 101 | 0.04 | 0.00 |
| 0.1-0.2 | 33 | 0.15 | 0.12 |
| 0.2-0.3 | 23 | 0.25 | 0.13 |
| 0.3-0.4 | 28 | 0.35 | 0.14 |
| 0.4-0.5 | 31 | 0.44 | 0.10 |
| 0.5-0.6 | 27 | 0.55 | 0.22 |
| 0.6-0.7 | 26 | 0.65 | 0.23 |
| 0.7-0.8 | 19 | 0.75 | 0.37 |
| 0.8-0.9 | 14 | 0.85 | 0.64 |
| 0.9-1.0 | 36 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27k** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0456 [-0.0140, +0.0856]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0381, +0.0377]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**tta27k minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0601 [+0.0039, +0.1276] *
- lineament_between_candidate_and_nearest_well: -0.0016 [-0.0357, +0.0283]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
