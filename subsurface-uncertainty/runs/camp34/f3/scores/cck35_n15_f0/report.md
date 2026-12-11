# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.144 | 0.966 | 0.099 | 0.722 | 0.60 | 66/338 | 34.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (cck35): Brier 0.0432, ECE 0.0435, reservoir fraction 0.037.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 152 | 0.02 | 0.14 |
| 0.1-0.2 | 56 | 0.15 | 0.07 |
| 0.2-0.3 | 27 | 0.25 | 0.11 |
| 0.3-0.4 | 37 | 0.34 | 0.30 |
| 0.4-0.5 | 15 | 0.44 | 0.33 |
| 0.5-0.6 | 24 | 0.53 | 0.46 |
| 0.6-0.7 | 14 | 0.67 | 0.71 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 8 | 0.84 | 1.00 |
| 0.9-1.0 | 1 | 0.94 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0401 [+0.0022, +0.1156] *
- lineament_between_candidate_and_nearest_well: +0.0136 [-0.0221, +0.0660]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**cck35 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.0191, +0.0752]
- lineament_between_candidate_and_nearest_well: +0.0119 [-0.0201, +0.0507]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
