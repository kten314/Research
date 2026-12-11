# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| tta27s | 0.132 | 0.399 | 0.143 | 0.898 | 0.74 | 129/338 | 32.4 | tta27s: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (tta27s): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (tta27s):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 135 | 0.02 | 0.04 |
| 0.1-0.2 | 25 | 0.15 | 0.12 |
| 0.2-0.3 | 32 | 0.25 | 0.00 |
| 0.3-0.4 | 17 | 0.34 | 0.24 |
| 0.4-0.5 | 17 | 0.45 | 0.18 |
| 0.5-0.6 | 14 | 0.56 | 0.21 |
| 0.6-0.7 | 11 | 0.66 | 0.18 |
| 0.7-0.8 | 23 | 0.74 | 0.43 |
| 0.8-0.9 | 26 | 0.86 | 0.38 |
| 0.9-1.0 | 38 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**tta27s** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0219 [-0.0226, +0.0592]
- lineament_between_candidate_and_nearest_well: +0.0065 [-0.0357, +0.0537]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**tta27s minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0364 [-0.0032, +0.0895]
- lineament_between_candidate_and_nearest_well: +0.0058 [-0.0333, +0.0437]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
