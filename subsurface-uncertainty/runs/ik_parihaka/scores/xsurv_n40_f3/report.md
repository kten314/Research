# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.225 | 0.657 | 0.155 | 0.484 | 0.20 | 85/302 | 59.2 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.192 | 0.569 | 0.132 | 0.727 | 0.70 | 2/302 | 48.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (xsurv): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 16 | 0.06 | 0.25 |
| 0.1-0.2 | 55 | 0.14 | 0.25 |
| 0.2-0.3 | 101 | 0.24 | 0.34 |
| 0.3-0.4 | 45 | 0.35 | 0.13 |
| 0.4-0.5 | 61 | 0.45 | 0.30 |
| 0.5-0.6 | 13 | 0.55 | 0.15 |
| 0.6-0.7 | 8 | 0.63 | 0.50 |
| 0.7-0.8 | 3 | 0.77 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0406 [-0.0674, +0.0148]
- lineament_between_candidate_and_nearest_well: -0.0451 [-0.0843, +0.0050]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0150 [-0.0526, +0.0582]
- lineament_between_candidate_and_nearest_well: -0.0525 [-0.1005, -0.0002] *

**xsurv minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0256 [-0.0434, -0.0105] *
- lineament_between_candidate_and_nearest_well: +0.0074 [-0.0162, +0.0245]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
