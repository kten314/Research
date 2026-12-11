# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.147 | 0.451 | 0.103 | 0.810 | 0.57 | 108/290 | 35.2 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.195 | 0.595 | 0.108 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.195 | 0.597 | 0.110 | 0.558 | 0.41 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (xsurv): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 45 | 0.05 | 0.00 |
| 0.1-0.2 | 42 | 0.15 | 0.07 |
| 0.2-0.3 | 59 | 0.25 | 0.14 |
| 0.3-0.4 | 36 | 0.35 | 0.25 |
| 0.4-0.5 | 50 | 0.44 | 0.34 |
| 0.5-0.6 | 25 | 0.56 | 0.52 |
| 0.6-0.7 | 17 | 0.63 | 0.29 |
| 0.7-0.8 | 11 | 0.74 | 0.91 |
| 0.8-0.9 | 5 | 0.85 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0282 [-0.0446, -0.0019] *
- lineament_between_candidate_and_nearest_well: -0.0408 [-0.0708, +0.0304]

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0290 [-0.1194, +0.0787]
- lineament_between_candidate_and_nearest_well: -0.0933 [-0.1987, +0.0159]

**xsurv minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0008 [-0.1037, +0.0765]
- lineament_between_candidate_and_nearest_well: +0.0525 [-0.0306, +0.1279]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
