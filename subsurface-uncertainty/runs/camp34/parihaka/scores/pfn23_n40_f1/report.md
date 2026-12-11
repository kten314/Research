# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.069 | 0.246 | 0.136 | 0.986 | 0.93 | 74/290 | 7.6 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.312 | 0.818 | 0.359 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.306 | 0.805 | 0.355 | 0.673 | 0.74 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (pfn23): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 115 | 0.04 | 0.00 |
| 0.1-0.2 | 41 | 0.15 | 0.00 |
| 0.2-0.3 | 40 | 0.25 | 0.05 |
| 0.3-0.4 | 20 | 0.35 | 0.20 |
| 0.4-0.5 | 26 | 0.44 | 0.69 |
| 0.5-0.6 | 14 | 0.54 | 0.86 |
| 0.6-0.7 | 9 | 0.65 | 1.00 |
| 0.7-0.8 | 9 | 0.75 | 1.00 |
| 0.8-0.9 | 7 | 0.85 | 1.00 |
| 0.9-1.0 | 9 | 0.95 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0153 [-0.0310, -0.0021] *
- lineament_between_candidate_and_nearest_well: -0.0169 [-0.0394, +0.0159]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0474 [+0.0152, +0.0650] *
- lineament_between_candidate_and_nearest_well: +0.0172 [-0.0038, +0.0410]

**pfn23 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0627 [-0.0983, -0.0176] *
- lineament_between_candidate_and_nearest_well: -0.0340 [-0.0540, +0.0162]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
