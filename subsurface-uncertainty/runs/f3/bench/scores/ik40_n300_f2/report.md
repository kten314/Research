# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.035 | 0.210 | 0.051 | 0.978 | 1.00 | 77/348 | 7.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.189 | 0.566 | 0.007 | 0.500 | 0.94 | 0/348 | 52.8 | constant = well success rate |
| nearest | 0.166 | 0.508 | 0.173 | 0.885 | 0.99 | 4/348 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik40): Brier 0.0174, ECE 0.0169, reservoir fraction 0.056.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 256 | 0.01 | 0.02 |
| 0.1-0.2 | 10 | 0.15 | 0.10 |
| 0.2-0.3 | 1 | 0.25 | 1.00 |
| 0.3-0.4 | 4 | 0.34 | 1.00 |
| 0.4-0.5 | 1 | 0.44 | 1.00 |
| 0.5-0.6 | 5 | 0.55 | 0.80 |
| 0.6-0.7 | 8 | 0.65 | 1.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 23 | 0.86 | 1.00 |
| 0.9-1.0 | 37 | 0.98 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0152 [-0.0296, +0.0013]
- lineament_between_candidate_and_nearest_well: +0.0011 [-0.0388, +0.0364]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0353, +0.0754]
- lineament_between_candidate_and_nearest_well: -0.0001 [-0.0508, +0.0387]

**ik40 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0088 [-0.0871, +0.0334]
- lineament_between_candidate_and_nearest_well: +0.0012 [-0.0567, +0.0283]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
