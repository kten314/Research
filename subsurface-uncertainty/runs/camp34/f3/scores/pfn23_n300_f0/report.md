# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.088 | 0.367 | 0.074 | 0.897 | 0.79 | 76/338 | 23.2 | pfn23 (B2'): per-candidate P on campaign wells (#34), scored locally |
| prior | 0.290 | 0.774 | 0.336 | 0.500 | 0.50 | 338/338 | 104.0 | constant = well success rate |
| nearest | 0.260 | 0.713 | 0.374 | 0.814 | 0.79 | 337/338 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn23): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 172 | 0.01 | 0.05 |
| 0.1-0.2 | 40 | 0.15 | 0.07 |
| 0.2-0.3 | 21 | 0.25 | 0.19 |
| 0.3-0.4 | 28 | 0.34 | 0.29 |
| 0.4-0.5 | 17 | 0.44 | 0.06 |
| 0.5-0.6 | 13 | 0.54 | 0.54 |
| 0.6-0.7 | 13 | 0.65 | 0.92 |
| 0.7-0.8 | 7 | 0.76 | 1.00 |
| 0.8-0.9 | 3 | 0.87 | 1.00 |
| 0.9-1.0 | 24 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0128 [-0.0529, +0.0249]
- lineament_between_candidate_and_nearest_well: +0.0234 [-0.0120, +0.0540]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0407 [+0.0253, +0.0516] *
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0108, +0.0014]

**pfn23 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0535 [-0.0808, -0.0252] *
- lineament_between_candidate_and_nearest_well: +0.0237 [-0.0091, +0.0548]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
