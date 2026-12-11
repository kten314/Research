# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.145 | 1.166 | 0.131 | 0.872 | 0.63 | 98/302 | 23.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.275 | 0.744 | 0.278 | 0.500 | 0.00 | 302/302 | 88.0 | constant = well success rate |
| nearest | 0.268 | 0.730 | 0.271 | 0.598 | 0.57 | 301/302 | 87.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ik_mapblk): Brier 0.0751, ECE 0.0838, reservoir fraction 0.036.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 185 | 0.00 | 0.03 |
| 0.1-0.2 | 9 | 0.18 | 0.78 |
| 0.2-0.3 | 3 | 0.25 | 0.33 |
| 0.3-0.4 | 7 | 0.35 | 0.43 |
| 0.4-0.5 | 29 | 0.44 | 0.76 |
| 0.5-0.6 | 13 | 0.53 | 0.54 |
| 0.6-0.7 | 5 | 0.62 | 0.80 |
| 0.7-0.8 | 6 | 0.75 | 0.67 |
| 0.8-0.9 | 1 | 0.81 | 0.00 |
| 0.9-1.0 | 44 | 1.00 | 0.64 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0249 [-0.1011, +0.2382]
- lineament_between_candidate_and_nearest_well: -0.0205 [-0.0729, +0.0217]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0228 [+0.0101, +0.0313] *
- lineament_between_candidate_and_nearest_well: -0.0042 [-0.0058, -0.0013] *

**ik_mapblk minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0477 [-0.1285, +0.2105]
- lineament_between_candidate_and_nearest_well: -0.0162 [-0.0715, +0.0274]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
