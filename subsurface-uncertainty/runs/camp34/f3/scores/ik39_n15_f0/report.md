# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik39 | 0.189 | 0.741 | 0.108 | 0.518 | 0.29 | 0/338 | 46.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ik39): Brier 0.0393, ECE 0.0339, reservoir fraction 0.037.

Reliability (ik39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 74 | 0.05 | 0.19 |
| 0.1-0.2 | 161 | 0.15 | 0.23 |
| 0.2-0.3 | 58 | 0.25 | 0.34 |
| 0.3-0.4 | 45 | 0.33 | 0.16 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik39** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1022 [+0.0140, +0.2349] *
- lineament_between_candidate_and_nearest_well: -0.0029 [-0.0343, +0.0450]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**ik39 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0630 [+0.0039, +0.1515] *
- lineament_between_candidate_and_nearest_well: -0.0046 [-0.0271, +0.0297]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
