# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.188 | 0.538 | 0.228 | 0.924 | 0.80 | 0/302 | 49.2 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn20): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 168 | 0.07 | 0.01 |
| 0.1-0.2 | 86 | 0.15 | 0.50 |
| 0.2-0.3 | 48 | 0.23 | 0.79 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0300 [-0.1314, +0.0734]
- lineament_between_candidate_and_nearest_well: +0.0023 [-0.0301, +0.0955]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**pfn20 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0082 [-0.0398, +0.0708]
- lineament_between_candidate_and_nearest_well: -0.0135 [-0.0554, +0.0057]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
