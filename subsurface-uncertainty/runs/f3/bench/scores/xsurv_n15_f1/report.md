# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.352 | 0.961 | 0.389 | 0.595 | 0.43 | 292/334 | 89.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.235 | 0.663 | 0.206 | 0.500 | 0.37 | 334/334 | 98.8 | constant = well success rate |
| nearest | 0.233 | 0.660 | 0.203 | 0.671 | 0.64 | 334/334 | 98.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (xsurv): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 4 | 0.07 | 0.25 |
| 0.1-0.2 | 6 | 0.15 | 0.33 |
| 0.2-0.3 | 17 | 0.24 | 0.12 |
| 0.3-0.4 | 15 | 0.35 | 0.13 |
| 0.4-0.5 | 36 | 0.45 | 0.14 |
| 0.5-0.6 | 42 | 0.55 | 0.29 |
| 0.6-0.7 | 48 | 0.64 | 0.25 |
| 0.7-0.8 | 94 | 0.74 | 0.23 |
| 0.8-0.9 | 55 | 0.85 | 0.45 |
| 0.9-1.0 | 17 | 0.93 | 0.24 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0317 [-0.0966, +0.0623]
- lineament_between_candidate_and_nearest_well: -0.0136 [-0.0359, +0.0500]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0136, +0.0167]
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0016, +0.0353] *

**xsurv minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0350 [-0.1133, +0.0747]
- lineament_between_candidate_and_nearest_well: -0.0172 [-0.0404, +0.0147]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
