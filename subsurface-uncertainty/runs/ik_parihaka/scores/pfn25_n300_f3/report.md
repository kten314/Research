# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn25 | 0.124 | 0.365 | 0.129 | 0.942 | 0.82 | 43/302 | 30.4 | pfn25: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn25): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn25):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 191 | 0.02 | 0.03 |
| 0.1-0.2 | 28 | 0.14 | 0.32 |
| 0.2-0.3 | 17 | 0.25 | 0.82 |
| 0.3-0.4 | 23 | 0.35 | 0.74 |
| 0.4-0.5 | 16 | 0.45 | 0.69 |
| 0.5-0.6 | 14 | 0.54 | 0.86 |
| 0.6-0.7 | 4 | 0.62 | 1.00 |
| 0.7-0.8 | 9 | 0.74 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn25** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0093 [-0.0135, +0.1085]
- lineament_between_candidate_and_nearest_well: -0.0190 [-0.0706, +0.0221]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**pfn25 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0072 [-0.0065, +0.0484]
- lineament_between_candidate_and_nearest_well: +0.0227 [-0.0003, +0.0375]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
