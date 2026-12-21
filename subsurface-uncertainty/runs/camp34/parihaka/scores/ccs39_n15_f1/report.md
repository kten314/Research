# Scores, fold 1

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.166 | 0.714 | 0.145 | 0.811 | 0.60 | 13/290 | 37.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.268 | 0.730 | 0.292 | 0.500 | 0.29 | 290/290 | 88.0 | constant = well success rate |
| nearest | 0.269 | 0.730 | 0.319 | 0.378 | 0.07 | 290/290 | 88.0 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 70/290 | -0.0 | truth |

Candidates 290, base rate 0.24, oracle payoff 42.0.

Voxel level (ccs39): Brier 0.0528, ECE 0.0575, reservoir fraction 0.037.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 180 | 0.02 | 0.10 |
| 0.1-0.2 | 64 | 0.15 | 0.34 |
| 0.2-0.3 | 17 | 0.25 | 0.59 |
| 0.3-0.4 | 16 | 0.34 | 0.62 |
| 0.4-0.5 | 10 | 0.44 | 0.70 |
| 0.5-0.6 | 3 | 0.50 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0840 [-0.1825, +0.0348]
- lineament_between_candidate_and_nearest_well: -0.1018 [-0.1907, -0.0013] *

**nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0015 [-0.0138, +0.0057]
- lineament_between_candidate_and_nearest_well: +0.0071 [-0.0007, +0.0126]

**ccs39 minus nearest** (290 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0855 [-0.1846, +0.0305]
- lineament_between_candidate_and_nearest_well: -0.1089 [-0.2033, -0.0016] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
