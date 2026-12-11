# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.115 | 0.344 | 0.101 | 0.933 | 0.83 | 59/302 | 23.8 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn25): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 182 | 0.02 | 0.03 |
| 0.1-0.2 | 22 | 0.15 | 0.18 |
| 0.2-0.3 | 12 | 0.26 | 0.50 |
| 0.3-0.4 | 26 | 0.35 | 0.62 |
| 0.4-0.5 | 33 | 0.45 | 0.85 |
| 0.5-0.6 | 15 | 0.55 | 0.73 |
| 0.6-0.7 | 5 | 0.66 | 0.80 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 3 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0152 [-0.0947, +0.0407]
- lineament_between_candidate_and_nearest_well: -0.0111 [-0.0554, +0.0170]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**pfn25 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0002 [-0.0719, +0.0520]
- lineament_between_candidate_and_nearest_well: +0.0414 [-0.0001, +0.0504]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
