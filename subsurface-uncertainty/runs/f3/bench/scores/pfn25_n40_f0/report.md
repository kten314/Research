# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.108 | 0.341 | 0.092 | 0.874 | 0.76 | 101/338 | 31.2 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn25): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 128 | 0.02 | 0.04 |
| 0.1-0.2 | 50 | 0.14 | 0.18 |
| 0.2-0.3 | 39 | 0.24 | 0.15 |
| 0.3-0.4 | 20 | 0.36 | 0.10 |
| 0.4-0.5 | 26 | 0.44 | 0.15 |
| 0.5-0.6 | 23 | 0.55 | 0.30 |
| 0.6-0.7 | 11 | 0.66 | 0.55 |
| 0.7-0.8 | 14 | 0.75 | 0.86 |
| 0.8-0.9 | 10 | 0.84 | 1.00 |
| 0.9-1.0 | 17 | 0.96 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0086 [-0.0652, +0.0887]
- lineament_between_candidate_and_nearest_well: +0.0268 [+0.0037, +0.0396] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**pfn25 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0010 [-0.0516, +0.1471]
- lineament_between_candidate_and_nearest_well: +0.0119 [-0.0155, +0.0304]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
