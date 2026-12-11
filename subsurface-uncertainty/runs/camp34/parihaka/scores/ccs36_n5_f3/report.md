# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs36 | 0.272 | 3.752 | 0.271 | 0.495 | 0.00 | 0/302 | 49.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.272 | 3.751 | 0.272 | 0.500 | 0.00 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs36): Brier 0.0534, ECE 0.0550, reservoir fraction 0.036.

Reliability (ccs36):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 302 | 0.00 | 0.27 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs36** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1948 [-0.0000, +0.3617]
- lineament_between_candidate_and_nearest_well: -0.0917 [-0.1316, +0.0449]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1948 [+0.0000, +0.3617]
- lineament_between_candidate_and_nearest_well: -0.0917 [-0.1316, +0.0449]

**ccs36 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0000 [-0.0000, +0.0000]
- lineament_between_candidate_and_nearest_well: +0.0000 [+0.0000, +0.0000]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
