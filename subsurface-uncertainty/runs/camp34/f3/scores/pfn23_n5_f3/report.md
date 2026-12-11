# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.075 | 0.288 | 0.182 | 0.996 | 1.00 | 121/330 | 9.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn23): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 74 | 0.04 | 0.00 |
| 0.1-0.2 | 14 | 0.18 | 0.00 |
| 0.2-0.3 | 85 | 0.24 | 0.00 |
| 0.3-0.4 | 36 | 0.34 | 0.00 |
| 0.4-0.5 | 39 | 0.45 | 0.41 |
| 0.5-0.6 | 5 | 0.52 | 0.80 |
| 0.6-0.7 | 5 | 0.68 | 1.00 |
| 0.7-0.8 | 64 | 0.76 | 1.00 |
| 0.8-0.9 | 8 | 0.81 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0324 [-0.2701, +0.0737]
- lineament_between_candidate_and_nearest_well: +0.0021 [-0.0038, +0.0540]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**pfn23 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0798 [-0.2662, +0.4181]
- lineament_between_candidate_and_nearest_well: -0.0403 [-0.0609, +0.0091]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
