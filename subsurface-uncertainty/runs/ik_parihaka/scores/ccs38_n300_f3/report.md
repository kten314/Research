# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.086 | 0.262 | 0.025 | 0.943 | 0.83 | 100/302 | 18.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs38): Brier 0.0502, ECE 0.0499, reservoir fraction 0.036.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 161 | 0.00 | 0.02 |
| 0.1-0.2 | 17 | 0.15 | 0.06 |
| 0.2-0.3 | 8 | 0.25 | 0.25 |
| 0.3-0.4 | 16 | 0.35 | 0.31 |
| 0.4-0.5 | 9 | 0.44 | 0.44 |
| 0.5-0.6 | 17 | 0.53 | 0.53 |
| 0.6-0.7 | 21 | 0.65 | 0.57 |
| 0.7-0.8 | 6 | 0.75 | 0.67 |
| 0.8-0.9 | 28 | 0.84 | 0.86 |
| 0.9-1.0 | 19 | 0.96 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0071 [-0.0220, +0.0885]
- lineament_between_candidate_and_nearest_well: -0.0176 [-0.0454, +0.0086]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**ccs38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0049 [-0.0462, +0.0612]
- lineament_between_candidate_and_nearest_well: +0.0240 [-0.0002, +0.0480]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
