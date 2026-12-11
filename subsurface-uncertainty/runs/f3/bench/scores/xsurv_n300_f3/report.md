# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.213 | 0.628 | 0.249 | 0.838 | 0.70 | 243/330 | 61.4 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.209 | 0.610 | 0.041 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.192 | 0.567 | 0.081 | 0.883 | 0.73 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (xsurv): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.06 | 0.00 |
| 0.1-0.2 | 9 | 0.15 | 0.00 |
| 0.2-0.3 | 45 | 0.27 | 0.02 |
| 0.3-0.4 | 31 | 0.35 | 0.06 |
| 0.4-0.5 | 68 | 0.46 | 0.07 |
| 0.5-0.6 | 43 | 0.56 | 0.37 |
| 0.6-0.7 | 39 | 0.64 | 0.36 |
| 0.7-0.8 | 50 | 0.74 | 0.58 |
| 0.8-0.9 | 31 | 0.85 | 0.71 |
| 0.9-1.0 | 12 | 0.94 | 0.67 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0334 [-0.0153, +0.0573]
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0183, +0.0191]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0212 [-0.0949, +0.1183]
- lineament_between_candidate_and_nearest_well: +0.0146 [-0.0224, +0.0487]

**xsurv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0546 [-0.1386, +0.1522]
- lineament_between_candidate_and_nearest_well: -0.0135 [-0.0472, +0.0178]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
