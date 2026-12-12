# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.260 | 2.536 | 0.234 | 0.381 | 0.10 | 0/302 | 49.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs37): Brier 0.0491, ECE 0.0519, reservoir fraction 0.036.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 246 | 0.03 | 0.31 |
| 0.1-0.2 | 56 | 0.13 | 0.11 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1844 [+0.0015, +0.3354] *
- lineament_between_candidate_and_nearest_well: -0.0833 [-0.1193, +0.0462]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1948 [+0.0000, +0.3617]
- lineament_between_candidate_and_nearest_well: -0.0917 [-0.1316, +0.0449]

**ccs37 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0104 [-0.0264, +0.0020]
- lineament_between_candidate_and_nearest_well: +0.0085 [-0.0017, +0.0131]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
