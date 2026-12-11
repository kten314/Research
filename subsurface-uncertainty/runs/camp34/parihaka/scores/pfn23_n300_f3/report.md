# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.115 | 0.339 | 0.080 | 0.926 | 0.82 | 57/302 | 26.0 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.240 | 0.673 | 0.205 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.210 | 0.613 | 0.293 | 0.851 | 0.83 | 270/302 | 76.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (pfn23): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 163 | 0.02 | 0.02 |
| 0.1-0.2 | 36 | 0.16 | 0.25 |
| 0.2-0.3 | 22 | 0.24 | 0.41 |
| 0.3-0.4 | 24 | 0.35 | 0.58 |
| 0.4-0.5 | 23 | 0.45 | 0.74 |
| 0.5-0.6 | 5 | 0.53 | 1.00 |
| 0.6-0.7 | 8 | 0.66 | 0.62 |
| 0.7-0.8 | 10 | 0.75 | 0.80 |
| 0.8-0.9 | 9 | 0.86 | 1.00 |
| 0.9-1.0 | 2 | 0.92 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0069 [-0.0175, +0.0997]
- lineament_between_candidate_and_nearest_well: -0.0071 [-0.0553, +0.0259]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0244 [+0.0184, +0.0385] *
- lineament_between_candidate_and_nearest_well: -0.0035 [-0.0105, +0.0041]

**pfn23 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0175 [-0.0359, +0.0623]
- lineament_between_candidate_and_nearest_well: -0.0036 [-0.0448, +0.0218]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
