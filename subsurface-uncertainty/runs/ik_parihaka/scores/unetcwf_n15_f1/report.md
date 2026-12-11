# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| unetcwf | 0.122 | 0.384 | 0.083 | 0.888 | 0.76 | 47/290 | 22.8 | unetcwf: scored locally from the notebook's candidate P (no realizations transferred) |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (unetcwf): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (unetcwf):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 87 | 0.06 | 0.00 |
| 0.1-0.2 | 83 | 0.16 | 0.12 |
| 0.2-0.3 | 28 | 0.26 | 0.21 |
| 0.3-0.4 | 45 | 0.33 | 0.36 |
| 0.4-0.5 | 19 | 0.44 | 0.84 |
| 0.5-0.6 | 20 | 0.55 | 0.75 |
| 0.6-0.7 | 4 | 0.65 | 0.75 |
| 0.7-0.8 | 4 | 0.74 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**unetcwf** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0064 [-0.0190, +0.0561]
- lineament_between_candidate_and_nearest_well: -0.0740 [-0.1163, +0.0062]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**unetcwf minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0354 [-0.0370, +0.1004]
- lineament_between_candidate_and_nearest_well: +0.0192 [-0.0411, +0.0824]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
