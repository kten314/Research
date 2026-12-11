# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.122 | 0.399 | 0.177 | 0.922 | 0.75 | 111/266 | 25.2 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.195 | 0.581 | 0.157 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.188 | 0.566 | 0.210 | 0.803 | 0.74 | 16/266 | 27.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (xsurv): Brier 0.0352, ECE 0.0352, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 28 | 0.06 | 0.04 |
| 0.1-0.2 | 43 | 0.14 | 0.02 |
| 0.2-0.3 | 52 | 0.25 | 0.00 |
| 0.3-0.4 | 32 | 0.34 | 0.06 |
| 0.4-0.5 | 34 | 0.45 | 0.12 |
| 0.5-0.6 | 16 | 0.56 | 0.31 |
| 0.6-0.7 | 16 | 0.64 | 0.50 |
| 0.7-0.8 | 14 | 0.76 | 0.71 |
| 0.8-0.9 | 12 | 0.86 | 0.75 |
| 0.9-1.0 | 19 | 0.95 | 0.95 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0064 [-0.0277, +0.0516]
- lineament_between_candidate_and_nearest_well: -0.0006 [-0.0104, +0.0204]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0093 [-0.0570, +0.0085]
- lineament_between_candidate_and_nearest_well: -0.0237 [-0.0318, +0.0033]

**xsurv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0029 [-0.0358, +0.0835]
- lineament_between_candidate_and_nearest_well: +0.0230 [+0.0001, +0.0280] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
