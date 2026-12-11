# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.391 | 1.069 | 0.429 | 0.568 | 0.36 | 301/334 | 93.6 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.212 | 0.616 | 0.140 | 0.500 | 0.37 | 0/334 | 52.2 | constant = well success rate |
| nearest | 0.210 | 0.612 | 0.139 | 0.759 | 0.48 | 209/334 | 59.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 87/334 | -0.0 | truth |

Candidates 334, base rate 0.26, oracle payoff 52.2.

Voxel level (xsurv): Brier 0.0579, ECE 0.0579, reservoir fraction 0.058.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 6 | 0.14 | 0.33 |
| 0.2-0.3 | 16 | 0.25 | 0.12 |
| 0.3-0.4 | 11 | 0.35 | 0.36 |
| 0.4-0.5 | 23 | 0.46 | 0.09 |
| 0.5-0.6 | 41 | 0.56 | 0.22 |
| 0.6-0.7 | 33 | 0.65 | 0.24 |
| 0.7-0.8 | 111 | 0.75 | 0.25 |
| 0.8-0.9 | 67 | 0.85 | 0.39 |
| 0.9-1.0 | 26 | 0.93 | 0.23 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0169 [-0.0604, +0.0811]
- lineament_between_candidate_and_nearest_well: +0.0057 [-0.0103, +0.0473]

**nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0019 [-0.0438, +0.0250]
- lineament_between_candidate_and_nearest_well: -0.0021 [-0.0037, +0.0267]

**xsurv minus nearest** (334 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0188 [-0.0855, +0.1249]
- lineament_between_candidate_and_nearest_well: +0.0078 [-0.0154, +0.0234]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
