# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.131 | 0.414 | 0.212 | 0.975 | 0.92 | 174/330 | 30.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (pfn23): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 49 | 0.04 | 0.00 |
| 0.1-0.2 | 23 | 0.16 | 0.00 |
| 0.2-0.3 | 31 | 0.25 | 0.00 |
| 0.3-0.4 | 52 | 0.35 | 0.00 |
| 0.4-0.5 | 23 | 0.44 | 0.00 |
| 0.5-0.6 | 17 | 0.54 | 0.00 |
| 0.6-0.7 | 11 | 0.65 | 0.00 |
| 0.7-0.8 | 16 | 0.76 | 0.31 |
| 0.8-0.9 | 67 | 0.87 | 0.82 |
| 0.9-1.0 | 41 | 0.93 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0203 [-0.0406, +0.1454]
- lineament_between_candidate_and_nearest_well: +0.0115 [-0.0020, +0.0316]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**pfn23 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0170 [-0.0357, +0.1433]
- lineament_between_candidate_and_nearest_well: +0.0102 [-0.0058, +0.0316]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
