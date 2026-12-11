# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.206 | 0.619 | 0.088 | 0.563 | 0.28 | 36/302 | 49.6 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (xsurv): Brier 0.0361, ECE 0.0361, reservoir fraction 0.036.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 51 | 0.06 | 0.22 |
| 0.1-0.2 | 68 | 0.15 | 0.19 |
| 0.2-0.3 | 107 | 0.24 | 0.32 |
| 0.3-0.4 | 40 | 0.35 | 0.25 |
| 0.4-0.5 | 29 | 0.45 | 0.41 |
| 0.5-0.6 | 3 | 0.54 | 0.33 |
| 0.6-0.7 | 2 | 0.62 | 0.50 |
| 0.7-0.8 | 2 | 0.73 | 0.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0125 [-0.0389, +0.0784]
- lineament_between_candidate_and_nearest_well: -0.0575 [-0.1181, -0.0101] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**xsurv minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0146 [-0.0293, +0.0059]
- lineament_between_candidate_and_nearest_well: -0.0158 [-0.0370, -0.0035] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
