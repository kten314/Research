# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.468 | 1.359 | 0.483 | 0.429 | 0.23 | 323/330 | 94.4 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.210 | 0.611 | 0.214 | 0.956 | 0.86 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (xsurv): Brier 0.1009, ECE 0.1009, reservoir fraction 0.101.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.2-0.3 | 4 | 0.25 | 0.50 |
| 0.3-0.4 | 3 | 0.34 | 0.67 |
| 0.4-0.5 | 16 | 0.46 | 0.12 |
| 0.5-0.6 | 30 | 0.56 | 0.37 |
| 0.6-0.7 | 38 | 0.64 | 0.34 |
| 0.7-0.8 | 82 | 0.75 | 0.37 |
| 0.8-0.9 | 86 | 0.86 | 0.26 |
| 0.9-1.0 | 71 | 0.94 | 0.21 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1556 [-0.0768, +0.2106]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0250, +0.0867]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.1628 [-0.1928, +0.0001]
- lineament_between_candidate_and_nearest_well: -0.0142 [-0.0862, +0.0319]

**xsurv minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.3184 [-0.0769, +0.3984]
- lineament_between_candidate_and_nearest_well: +0.0276 [-0.0561, +0.1668]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
