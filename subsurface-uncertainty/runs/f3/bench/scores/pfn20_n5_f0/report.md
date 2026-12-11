# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.147 | 0.450 | 0.064 | 0.787 | 0.47 | 39/338 | 38.4 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.178 | 0.543 | 0.031 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.175 | 0.533 | 0.103 | 0.691 | 0.44 | 0/338 | 46.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn20): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 77 | 0.08 | 0.00 |
| 0.1-0.2 | 91 | 0.16 | 0.20 |
| 0.2-0.3 | 73 | 0.25 | 0.19 |
| 0.3-0.4 | 58 | 0.34 | 0.38 |
| 0.4-0.5 | 33 | 0.45 | 0.61 |
| 0.5-0.6 | 6 | 0.54 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0129 [-0.0660, +0.0685]
- lineament_between_candidate_and_nearest_well: +0.0159 [-0.0146, +0.0577]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0389 [-0.0926, +0.0668]
- lineament_between_candidate_and_nearest_well: +0.0546 [+0.0051, +0.1214] *

**pfn20 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0260 [-0.0105, +0.0458]
- lineament_between_candidate_and_nearest_well: -0.0387 [-0.0794, -0.0026] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
