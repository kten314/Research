# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik38 | 0.088 | 0.278 | 0.107 | 0.953 | 0.85 | 128/302 | 20.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik38): Brier 0.0497, ECE 0.0473, reservoir fraction 0.036.

Reliability (ik38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 143 | 0.02 | 0.00 |
| 0.1-0.2 | 9 | 0.15 | 0.00 |
| 0.2-0.3 | 12 | 0.25 | 0.08 |
| 0.3-0.4 | 10 | 0.34 | 0.10 |
| 0.4-0.5 | 13 | 0.44 | 0.15 |
| 0.5-0.6 | 33 | 0.52 | 0.24 |
| 0.6-0.7 | 32 | 0.65 | 0.88 |
| 0.7-0.8 | 11 | 0.75 | 0.91 |
| 0.8-0.9 | 23 | 0.84 | 0.78 |
| 0.9-1.0 | 16 | 0.95 | 0.88 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0060 [-0.0299, +0.0482]
- lineament_between_candidate_and_nearest_well: -0.0245 [-0.0579, +0.0066]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ik38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0082 [-0.0818, +0.0334]
- lineament_between_candidate_and_nearest_well: +0.0171 [-0.0016, +0.0455]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
