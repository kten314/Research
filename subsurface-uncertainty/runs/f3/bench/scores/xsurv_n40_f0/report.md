# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.360 | 0.986 | 0.431 | 0.684 | 0.50 | 301/338 | 96.2 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.192 | 0.574 | 0.119 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.183 | 0.555 | 0.127 | 0.859 | 0.63 | 14/338 | 45.4 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (xsurv): Brier 0.0371, ECE 0.0371, reservoir fraction 0.037.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 2 | 0.06 | 0.50 |
| 0.1-0.2 | 7 | 0.15 | 0.14 |
| 0.2-0.3 | 9 | 0.24 | 0.22 |
| 0.3-0.4 | 19 | 0.35 | 0.16 |
| 0.4-0.5 | 40 | 0.46 | 0.07 |
| 0.5-0.6 | 35 | 0.56 | 0.09 |
| 0.6-0.7 | 62 | 0.64 | 0.13 |
| 0.7-0.8 | 82 | 0.75 | 0.28 |
| 0.8-0.9 | 46 | 0.85 | 0.33 |
| 0.9-1.0 | 36 | 0.94 | 0.53 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0260 [-0.0334, +0.1477]
- lineament_between_candidate_and_nearest_well: -0.0136 [-0.0616, +0.0344]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0076 [-0.0786, +0.0027]
- lineament_between_candidate_and_nearest_well: +0.0149 [+0.0034, +0.0276] *

**xsurv minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0336 [-0.0249, +0.2215]
- lineament_between_candidate_and_nearest_well: -0.0286 [-0.0892, +0.0283]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
