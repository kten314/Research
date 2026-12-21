# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.176 | 0.734 | 0.139 | 0.789 | 0.48 | 22/302 | 39.0 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.236 | 0.665 | 0.195 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.231 | 0.654 | 0.204 | 0.811 | 0.68 | 302/302 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs39): Brier 0.0454, ECE 0.0487, reservoir fraction 0.036.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 163 | 0.02 | 0.12 |
| 0.1-0.2 | 64 | 0.16 | 0.36 |
| 0.2-0.3 | 26 | 0.25 | 0.42 |
| 0.3-0.4 | 27 | 0.34 | 0.37 |
| 0.4-0.5 | 10 | 0.44 | 0.90 |
| 0.5-0.6 | 9 | 0.53 | 0.78 |
| 0.6-0.7 | 2 | 0.62 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0898 [-0.0214, +0.1946]
- lineament_between_candidate_and_nearest_well: -0.0285 [-0.0479, +0.0291]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [+0.0057, +0.0258] *
- lineament_between_candidate_and_nearest_well: -0.0083 [-0.0123, -0.0001] *

**ccs39 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0736 [-0.0285, +0.1688]
- lineament_between_candidate_and_nearest_well: -0.0203 [-0.0392, +0.0310]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
