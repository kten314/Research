# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.265 | 0.737 | 0.304 | 0.717 | 0.54 | 266/334 | 78.6 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.193 | 0.574 | 0.004 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.178 | 0.538 | 0.086 | 0.814 | 0.70 | 3/334 | 50.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (xsurv): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 3 | 0.08 | 0.33 |
| 0.1-0.2 | 12 | 0.14 | 0.17 |
| 0.2-0.3 | 27 | 0.24 | 0.04 |
| 0.3-0.4 | 26 | 0.35 | 0.12 |
| 0.4-0.5 | 63 | 0.46 | 0.14 |
| 0.5-0.6 | 52 | 0.56 | 0.21 |
| 0.6-0.7 | 52 | 0.64 | 0.27 |
| 0.7-0.8 | 58 | 0.73 | 0.31 |
| 0.8-0.9 | 35 | 0.85 | 0.71 |
| 0.9-1.0 | 6 | 0.93 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0253 [+0.0048, +0.0573] *
- lineament_between_candidate_and_nearest_well: +0.0080 [-0.0069, +0.0330]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0211 [-0.0458, +0.0608]
- lineament_between_candidate_and_nearest_well: -0.0010 [-0.0165, +0.0487]

**xsurv minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0042 [-0.0537, +0.0941]
- lineament_between_candidate_and_nearest_well: +0.0090 [-0.0383, +0.0362]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
