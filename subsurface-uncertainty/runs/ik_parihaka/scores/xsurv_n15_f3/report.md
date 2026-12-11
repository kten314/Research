# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.244 | 0.708 | 0.184 | 0.413 | 0.17 | 90/302 | 66.2 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (xsurv): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 18 | 0.06 | 0.39 |
| 0.1-0.2 | 43 | 0.15 | 0.33 |
| 0.2-0.3 | 99 | 0.24 | 0.31 |
| 0.3-0.4 | 52 | 0.35 | 0.21 |
| 0.4-0.5 | 56 | 0.46 | 0.23 |
| 0.5-0.6 | 21 | 0.55 | 0.19 |
| 0.6-0.7 | 9 | 0.63 | 0.22 |
| 0.7-0.8 | 2 | 0.73 | 0.00 |
| 0.8-0.9 | 2 | 0.83 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0207 [-0.0192, +0.0747]
- lineament_between_candidate_and_nearest_well: -0.0352 [-0.0686, +0.0142]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**xsurv minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0011 [-0.0165, +0.0181]
- lineament_between_candidate_and_nearest_well: -0.0041 [-0.0683, +0.0630]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
