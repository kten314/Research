# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.174 | 0.518 | 0.129 | 0.756 | 0.52 | 132/290 | 43.8 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.185 | 0.558 | 0.041 | 0.500 | 0.29 | 0/290 | 42.0 | constant = well success rate |
| nearest | 0.181 | 0.545 | 0.293 | 0.980 | 0.88 | 0/290 | 42.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (xsurv): Brier 0.0365, ECE 0.0365, reservoir fraction 0.037.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 28 | 0.05 | 0.00 |
| 0.1-0.2 | 34 | 0.14 | 0.03 |
| 0.2-0.3 | 56 | 0.24 | 0.16 |
| 0.3-0.4 | 40 | 0.35 | 0.23 |
| 0.4-0.5 | 62 | 0.44 | 0.29 |
| 0.5-0.6 | 24 | 0.56 | 0.38 |
| 0.6-0.7 | 20 | 0.64 | 0.45 |
| 0.7-0.8 | 20 | 0.74 | 0.50 |
| 0.8-0.9 | 6 | 0.84 | 0.83 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0195 [-0.0279, +0.0597]
- lineament_between_candidate_and_nearest_well: +0.0088 [+0.0040, +0.0211] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0613 [-0.1329, +0.0161]
- lineament_between_candidate_and_nearest_well: +0.0128 [+0.0000, +0.0355] *

**xsurv minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0808 [-0.0030, +0.1376]
- lineament_between_candidate_and_nearest_well: -0.0040 [-0.0180, +0.0079]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
