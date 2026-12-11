# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.209 | 0.619 | 0.163 | 0.789 | 0.55 | 0/302 | 49.2 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn25): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 140 | 0.07 | 0.07 |
| 0.1-0.2 | 154 | 0.14 | 0.45 |
| 0.2-0.3 | 8 | 0.22 | 0.38 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0266 [-0.1430, +0.0876]
- lineament_between_candidate_and_nearest_well: +0.0065 [-0.0294, +0.1083]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**pfn25 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0116 [-0.0275, +0.0591]
- lineament_between_candidate_and_nearest_well: -0.0093 [-0.0415, +0.0063]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
