# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19ap | 0.191 | 0.610 | 0.088 | 0.496 | 0.31 | 7/338 | 48.6 | np19ap: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19ap): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19ap):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 102 | 0.07 | 0.26 |
| 0.1-0.2 | 144 | 0.15 | 0.16 |
| 0.2-0.3 | 69 | 0.24 | 0.29 |
| 0.3-0.4 | 16 | 0.33 | 0.44 |
| 0.4-0.5 | 5 | 0.46 | 0.20 |
| 0.5-0.6 | 1 | 0.52 | 0.00 |
| 0.6-0.7 | 1 | 0.67 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19ap** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0280 [-0.1628, +0.0035]
- lineament_between_candidate_and_nearest_well: +0.0414 [+0.0102, +0.0627] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**np19ap minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0204 [-0.0842, +0.0029]
- lineament_between_candidate_and_nearest_well: +0.0265 [+0.0031, +0.0468] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
