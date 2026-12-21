# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.195 | 0.605 | 0.088 | 0.566 | 0.25 | 76/338 | 60.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.201 | 0.594 | 0.226 | 0.773 | 0.59 | 20/338 | 35.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs38): Brier 0.0404, ECE 0.0362, reservoir fraction 0.037.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 38 | 0.05 | 0.13 |
| 0.1-0.2 | 83 | 0.16 | 0.16 |
| 0.2-0.3 | 52 | 0.25 | 0.29 |
| 0.3-0.4 | 89 | 0.35 | 0.31 |
| 0.4-0.5 | 31 | 0.44 | 0.26 |
| 0.5-0.6 | 36 | 0.52 | 0.25 |
| 0.6-0.7 | 8 | 0.63 | 0.00 |
| 0.7-0.8 | 1 | 0.75 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0808 [+0.0181, +0.1654] *
- lineament_between_candidate_and_nearest_well: +0.0108 [-0.0065, +0.0351]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0392 [+0.0101, +0.0834] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0072, +0.0153]

**ccs38 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0416 [+0.0044, +0.0821] *
- lineament_between_candidate_and_nearest_well: +0.0091 [-0.0060, +0.0351]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
