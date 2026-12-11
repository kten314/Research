# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.117 | 0.370 | 0.071 | 0.898 | 0.78 | 64/302 | 24.8 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn23): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 174 | 0.02 | 0.04 |
| 0.1-0.2 | 24 | 0.15 | 0.33 |
| 0.2-0.3 | 22 | 0.25 | 0.27 |
| 0.3-0.4 | 17 | 0.36 | 0.65 |
| 0.4-0.5 | 19 | 0.44 | 0.63 |
| 0.5-0.6 | 9 | 0.55 | 0.89 |
| 0.6-0.7 | 10 | 0.67 | 0.60 |
| 0.7-0.8 | 7 | 0.75 | 0.86 |
| 0.8-0.9 | 13 | 0.85 | 0.85 |
| 0.9-1.0 | 7 | 0.93 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0386 [-0.1069, +0.0533]
- lineament_between_candidate_and_nearest_well: -0.0178 [-0.0501, +0.0095]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**pfn23 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0614 [-0.1343, +0.0358]
- lineament_between_candidate_and_nearest_well: -0.0135 [-0.0488, +0.0152]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
