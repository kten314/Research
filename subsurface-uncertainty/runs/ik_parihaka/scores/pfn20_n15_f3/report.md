# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.164 | 0.473 | 0.152 | 0.905 | 0.70 | 6/302 | 45.6 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn20): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 94 | 0.06 | 0.00 |
| 0.1-0.2 | 104 | 0.14 | 0.13 |
| 0.2-0.3 | 78 | 0.25 | 0.56 |
| 0.3-0.4 | 20 | 0.33 | 0.90 |
| 0.4-0.5 | 6 | 0.43 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0239 [-0.0063, +0.0968]
- lineament_between_candidate_and_nearest_well: -0.0156 [-0.0738, +0.0439]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**pfn20 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0043 [-0.0011, +0.0180]
- lineament_between_candidate_and_nearest_well: +0.0155 [-0.0038, +0.0314]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
