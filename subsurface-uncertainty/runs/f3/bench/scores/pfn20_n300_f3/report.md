# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.050 | 0.195 | 0.124 | 0.994 | 1.00 | 117/330 | 10.0 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn20): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 84 | 0.04 | 0.00 |
| 0.1-0.2 | 55 | 0.16 | 0.00 |
| 0.2-0.3 | 54 | 0.24 | 0.02 |
| 0.3-0.4 | 18 | 0.35 | 0.06 |
| 0.4-0.5 | 11 | 0.44 | 0.18 |
| 0.5-0.6 | 15 | 0.54 | 0.27 |
| 0.6-0.7 | 5 | 0.66 | 0.40 |
| 0.7-0.8 | 5 | 0.72 | 0.80 |
| 0.8-0.9 | 6 | 0.85 | 1.00 |
| 0.9-1.0 | 77 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0013 [-0.0374, +0.0165]
- lineament_between_candidate_and_nearest_well: -0.0052 [-0.0154, +0.0154]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**pfn20 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0199 [-0.1209, +0.1114]
- lineament_between_candidate_and_nearest_well: -0.0197 [-0.0547, +0.0249]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
