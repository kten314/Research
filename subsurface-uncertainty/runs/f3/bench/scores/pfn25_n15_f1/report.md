# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.171 | 0.492 | 0.134 | 0.818 | 0.58 | 157/334 | 42.0 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (pfn25): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 86 | 0.03 | 0.00 |
| 0.1-0.2 | 29 | 0.17 | 0.03 |
| 0.2-0.3 | 39 | 0.25 | 0.21 |
| 0.3-0.4 | 20 | 0.34 | 0.25 |
| 0.4-0.5 | 31 | 0.45 | 0.39 |
| 0.5-0.6 | 29 | 0.56 | 0.38 |
| 0.6-0.7 | 24 | 0.65 | 0.33 |
| 0.7-0.8 | 35 | 0.74 | 0.46 |
| 0.8-0.9 | 33 | 0.84 | 0.55 |
| 0.9-1.0 | 8 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0104 [-0.0785, +0.0694]
- lineament_between_candidate_and_nearest_well: +0.0232 [+0.0071, +0.0398] *

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**pfn25 minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0071 [-0.0649, +0.0527]
- lineament_between_candidate_and_nearest_well: +0.0196 [+0.0039, +0.0281] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
