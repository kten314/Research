# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.174 | 0.501 | 0.160 | 0.897 | 0.67 | 0/302 | 49.2 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn21): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 96 | 0.06 | 0.01 |
| 0.1-0.2 | 134 | 0.14 | 0.24 |
| 0.2-0.3 | 57 | 0.24 | 0.60 |
| 0.3-0.4 | 15 | 0.36 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0239 [-0.0104, +0.0989]
- lineament_between_candidate_and_nearest_well: -0.0175 [-0.0818, +0.0488]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**pfn21 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0043 [-0.0063, +0.0192]
- lineament_between_candidate_and_nearest_well: +0.0137 [-0.0070, +0.0242]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
