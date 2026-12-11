# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.368 | 1.010 | 0.438 | 0.674 | 0.50 | 303/338 | 96.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.206 | 0.604 | 0.169 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.200 | 0.591 | 0.219 | 0.791 | 0.74 | 115/338 | 36.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (xsurv): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 1 | 0.04 | 0.00 |
| 0.1-0.2 | 8 | 0.14 | 0.25 |
| 0.2-0.3 | 10 | 0.25 | 0.20 |
| 0.3-0.4 | 16 | 0.35 | 0.12 |
| 0.4-0.5 | 37 | 0.46 | 0.11 |
| 0.5-0.6 | 33 | 0.56 | 0.03 |
| 0.6-0.7 | 66 | 0.64 | 0.15 |
| 0.7-0.8 | 78 | 0.75 | 0.28 |
| 0.8-0.9 | 54 | 0.85 | 0.35 |
| 0.9-1.0 | 35 | 0.94 | 0.46 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0253 [-0.0719, +0.1360]
- lineament_between_candidate_and_nearest_well: -0.0005 [-0.0334, +0.0331]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0145 [-0.0529, +0.0091]
- lineament_between_candidate_and_nearest_well: +0.0007 [-0.0031, +0.0099]

**xsurv minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0398 [-0.0810, +0.1898]
- lineament_between_candidate_and_nearest_well: -0.0012 [-0.0366, +0.0361]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
