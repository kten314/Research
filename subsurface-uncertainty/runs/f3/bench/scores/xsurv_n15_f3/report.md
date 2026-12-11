# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.340 | 0.933 | 0.355 | 0.588 | 0.47 | 302/330 | 87.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.208 | 0.608 | 0.027 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.204 | 0.598 | 0.025 | 0.903 | 0.74 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (xsurv): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 3 | 0.16 | 0.00 |
| 0.2-0.3 | 7 | 0.27 | 0.14 |
| 0.3-0.4 | 18 | 0.36 | 0.22 |
| 0.4-0.5 | 45 | 0.46 | 0.18 |
| 0.5-0.6 | 51 | 0.56 | 0.35 |
| 0.6-0.7 | 55 | 0.64 | 0.25 |
| 0.7-0.8 | 93 | 0.75 | 0.30 |
| 0.8-0.9 | 34 | 0.85 | 0.41 |
| 0.9-1.0 | 24 | 0.94 | 0.42 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0303 [-0.0212, +0.0762]
- lineament_between_candidate_and_nearest_well: -0.0109 [-0.0465, +0.0189]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0455 [-0.1322, +0.0296]
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0384, +0.0698]

**xsurv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0758 [-0.0518, +0.2063]
- lineament_between_candidate_and_nearest_well: -0.0189 [-0.1139, +0.0599]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
