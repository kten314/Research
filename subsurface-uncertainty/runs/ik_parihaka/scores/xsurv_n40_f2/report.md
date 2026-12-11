# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| xsurv | 0.218 | 0.647 | 0.224 | 0.757 | 0.51 | 156/273 | 44.6 | xsurv zero-shot (synthetic-trained); scored locally from the notebook's candidate P and block volumes |
| prior | 0.187 | 0.563 | 0.045 | 0.500 | 0.13 | 0/273 | 40.2 | constant = well success rate |
| nearest | 0.174 | 0.525 | 0.295 | 0.961 | 0.84 | 0/273 | 40.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 67/273 | 0.0 | truth |

Candidates 273, base rate 0.25, oracle payoff 40.2.

Voxel level (xsurv): Brier 0.0353, ECE 0.0353, reservoir fraction 0.035.

Reliability (xsurv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 17 | 0.06 | 0.00 |
| 0.1-0.2 | 26 | 0.14 | 0.04 |
| 0.2-0.3 | 49 | 0.25 | 0.08 |
| 0.3-0.4 | 25 | 0.34 | 0.16 |
| 0.4-0.5 | 48 | 0.45 | 0.29 |
| 0.5-0.6 | 16 | 0.55 | 0.19 |
| 0.6-0.7 | 20 | 0.64 | 0.40 |
| 0.7-0.8 | 34 | 0.75 | 0.38 |
| 0.8-0.9 | 22 | 0.86 | 0.55 |
| 0.9-1.0 | 16 | 0.94 | 0.50 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**xsurv** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0181 [-0.0285, +0.0476]
- lineament_between_candidate_and_nearest_well: +0.0065 [-0.0460, +0.0350]

**nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0161 [-0.0372, +0.0406]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0410, +0.0191]

**xsurv minus nearest** (273 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0020 [-0.0382, +0.0760]
- lineament_between_candidate_and_nearest_well: +0.0131 [-0.0217, +0.0283]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
