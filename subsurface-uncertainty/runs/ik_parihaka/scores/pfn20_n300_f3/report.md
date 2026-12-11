# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.140 | 0.386 | 0.147 | 0.938 | 0.75 | 25/302 | 35.2 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn20): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 182 | 0.01 | 0.03 |
| 0.1-0.2 | 31 | 0.15 | 0.26 |
| 0.2-0.3 | 47 | 0.25 | 0.83 |
| 0.3-0.4 | 16 | 0.34 | 0.38 |
| 0.4-0.5 | 17 | 0.45 | 0.88 |
| 0.5-0.6 | 2 | 0.53 | 1.00 |
| 0.6-0.7 | 3 | 0.63 | 1.00 |
| 0.7-0.8 | 4 | 0.72 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0046 [-0.0206, +0.1021]
- lineament_between_candidate_and_nearest_well: -0.0327 [-0.0828, +0.0117]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**pfn20 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0025 [-0.0137, +0.0437]
- lineament_between_candidate_and_nearest_well: +0.0090 [-0.0003, +0.0203]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
