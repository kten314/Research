# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.302 | 0.841 | 0.373 | 0.715 | 0.53 | 273/338 | 86.0 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (xsurv): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 10 | 0.07 | 0.30 |
| 0.1-0.2 | 8 | 0.15 | 0.00 |
| 0.2-0.3 | 19 | 0.26 | 0.26 |
| 0.3-0.4 | 28 | 0.35 | 0.00 |
| 0.4-0.5 | 53 | 0.45 | 0.09 |
| 0.5-0.6 | 40 | 0.56 | 0.10 |
| 0.6-0.7 | 49 | 0.64 | 0.18 |
| 0.7-0.8 | 78 | 0.75 | 0.27 |
| 0.8-0.9 | 30 | 0.85 | 0.63 |
| 0.9-1.0 | 23 | 0.94 | 0.52 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0558 [-0.0278, +0.1218]
- lineament_between_candidate_and_nearest_well: +0.0267 [-0.0085, +0.0875]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**xsurv minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0700 [-0.0264, +0.1637]
- lineament_between_candidate_and_nearest_well: +0.0113 [-0.0308, +0.0534]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
