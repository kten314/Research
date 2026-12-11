# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| np19apu | 0.184 | 0.559 | 0.066 | 0.554 | 0.24 | 17/338 | 51.6 | np19apu: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (np19apu): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (np19apu):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 40 | 0.08 | 0.17 |
| 0.1-0.2 | 124 | 0.15 | 0.22 |
| 0.2-0.3 | 92 | 0.25 | 0.25 |
| 0.3-0.4 | 65 | 0.34 | 0.29 |
| 0.4-0.5 | 13 | 0.43 | 0.15 |
| 0.5-0.6 | 4 | 0.53 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**np19apu** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0225 [-0.1648, -0.0022] *
- lineament_between_candidate_and_nearest_well: +0.0382 [+0.0139, +0.0633] *

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**np19apu minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0149 [-0.0862, -0.0046] *
- lineament_between_candidate_and_nearest_well: +0.0232 [+0.0106, +0.0353] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
