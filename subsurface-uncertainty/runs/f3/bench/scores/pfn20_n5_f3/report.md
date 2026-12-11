# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn20 | 0.174 | 0.519 | 0.206 | 0.899 | 0.73 | 241/330 | 57.6 | pfn20: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn20): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn20):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 88 | 0.15 | 0.00 |
| 0.3-0.4 | 1 | 0.40 | 0.00 |
| 0.4-0.5 | 52 | 0.46 | 0.06 |
| 0.5-0.6 | 81 | 0.55 | 0.23 |
| 0.6-0.7 | 73 | 0.65 | 0.60 |
| 0.7-0.8 | 31 | 0.74 | 0.87 |
| 0.8-0.9 | 4 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn20** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0437 [-0.0768, +0.1278]
- lineament_between_candidate_and_nearest_well: -0.0300 [-0.0900, +0.0118]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**pfn20 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.2065 [+0.0311, +0.2455] *
- lineament_between_candidate_and_nearest_well: -0.0158 [-0.0725, +0.0561]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
