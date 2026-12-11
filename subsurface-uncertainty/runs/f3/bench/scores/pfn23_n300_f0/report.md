# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| pfn23 | 0.106 | 0.410 | 0.067 | 0.880 | 0.74 | 101/338 | 28.2 | pfn23: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (pfn23): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (pfn23):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 158 | 0.02 | 0.04 |
| 0.1-0.2 | 30 | 0.14 | 0.17 |
| 0.2-0.3 | 26 | 0.25 | 0.12 |
| 0.3-0.4 | 23 | 0.35 | 0.22 |
| 0.4-0.5 | 21 | 0.45 | 0.19 |
| 0.5-0.6 | 22 | 0.55 | 0.36 |
| 0.6-0.7 | 16 | 0.67 | 0.69 |
| 0.7-0.8 | 12 | 0.76 | 0.67 |
| 0.8-0.9 | 10 | 0.85 | 0.80 |
| 0.9-1.0 | 20 | 0.97 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**pfn23** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0317 [-0.0849, +0.0360]
- lineament_between_candidate_and_nearest_well: +0.0417 [-0.0173, +0.1122]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**pfn23 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0174 [-0.0836, +0.0656]
- lineament_between_candidate_and_nearest_well: +0.0264 [-0.0188, +0.0781]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
