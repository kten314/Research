# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.186 | 0.613 | 0.069 | 0.612 | 0.29 | 75/338 | 56.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs36): Brier 0.0479, ECE 0.0492, reservoir fraction 0.037.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.04 | 0.10 |
| 0.1-0.2 | 84 | 0.16 | 0.15 |
| 0.2-0.3 | 43 | 0.25 | 0.28 |
| 0.3-0.4 | 85 | 0.35 | 0.33 |
| 0.4-0.5 | 31 | 0.44 | 0.29 |
| 0.5-0.6 | 38 | 0.52 | 0.29 |
| 0.6-0.7 | 5 | 0.64 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0803 [+0.0203, +0.1603] *
- lineament_between_candidate_and_nearest_well: +0.0104 [-0.0078, +0.0363]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**ccs36 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0411 [+0.0053, +0.0769] *
- lineament_between_candidate_and_nearest_well: +0.0087 [-0.0082, +0.0345]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
