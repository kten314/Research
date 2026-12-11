# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn21 | 0.184 | 0.524 | 0.224 | 0.931 | 0.77 | 0/302 | 49.2 | pfn21: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn21): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn21):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 168 | 0.07 | 0.01 |
| 0.1-0.2 | 83 | 0.15 | 0.49 |
| 0.2-0.3 | 51 | 0.23 | 0.78 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn21** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0287 [-0.1294, +0.0729]
- lineament_between_candidate_and_nearest_well: +0.0018 [-0.0302, +0.0943]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0382 [-0.2021, +0.1160]
- lineament_between_candidate_and_nearest_well: +0.0158 [-0.0357, +0.1509]

**pfn21 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0095 [-0.0397, +0.0727]
- lineament_between_candidate_and_nearest_well: -0.0140 [-0.0566, +0.0055]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
