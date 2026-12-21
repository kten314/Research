# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.138 | 0.555 | 0.130 | 0.904 | 0.70 | 133/302 | 27.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs38): Brier 0.0617, ECE 0.0672, reservoir fraction 0.036.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 127 | 0.02 | 0.00 |
| 0.1-0.2 | 23 | 0.15 | 0.22 |
| 0.2-0.3 | 8 | 0.25 | 0.00 |
| 0.3-0.4 | 11 | 0.32 | 0.18 |
| 0.4-0.5 | 6 | 0.44 | 0.17 |
| 0.5-0.6 | 16 | 0.54 | 0.31 |
| 0.6-0.7 | 20 | 0.66 | 0.45 |
| 0.7-0.8 | 10 | 0.75 | 0.30 |
| 0.8-0.9 | 36 | 0.85 | 0.64 |
| 0.9-1.0 | 45 | 0.98 | 0.76 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0470 [-0.0971, +0.1501]
- lineament_between_candidate_and_nearest_well: -0.0140 [-0.0215, -0.0004] *

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ccs38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0698 [-0.1245, +0.1280]
- lineament_between_candidate_and_nearest_well: -0.0097 [-0.0187, +0.0043]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
