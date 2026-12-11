# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapblk | 0.074 | 0.457 | 0.087 | 0.931 | 0.99 | 107/348 | 22.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (ik_mapblk): Brier 0.0304, ECE 0.0336, reservoir fraction 0.056.

Reliability (ik_mapblk):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 210 | 0.00 | 0.03 |
| 0.1-0.2 | 10 | 0.14 | 0.00 |
| 0.2-0.3 | 2 | 0.25 | 0.00 |
| 0.3-0.4 | 19 | 0.36 | 0.42 |
| 0.4-0.5 | 5 | 0.44 | 0.60 |
| 0.5-0.6 | 3 | 0.50 | 0.00 |
| 0.6-0.7 | 28 | 0.62 | 0.00 |
| 0.9-1.0 | 71 | 1.00 | 0.99 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapblk** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0506 [-0.0357, +0.1191]
- lineament_between_candidate_and_nearest_well: -0.0030 [-0.0196, +0.0098]

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**ik_mapblk minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0377 [-0.0462, +0.1086]
- lineament_between_candidate_and_nearest_well: -0.0066 [-0.0235, +0.0088]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
