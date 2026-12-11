# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.138 | 1.087 | 0.176 | 0.901 | 0.98 | 165/330 | 36.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.240 | 0.674 | 0.181 | 0.500 | 1.00 | 330/330 | 93.2 | constant = well success rate |
| nearest | 0.237 | 0.667 | 0.195 | 0.837 | 0.64 | 330/330 | 93.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (rk35): Brier 0.0788, ECE 0.0765, reservoir fraction 0.101.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 146 | 0.00 | 0.05 |
| 0.1-0.2 | 12 | 0.17 | 0.08 |
| 0.2-0.3 | 1 | 0.25 | 0.00 |
| 0.3-0.4 | 6 | 0.35 | 0.00 |
| 0.4-0.5 | 9 | 0.44 | 0.00 |
| 0.5-0.6 | 35 | 0.52 | 0.06 |
| 0.6-0.7 | 23 | 0.65 | 0.22 |
| 0.7-0.8 | 2 | 0.75 | 0.00 |
| 0.8-0.9 | 3 | 0.83 | 1.00 |
| 0.9-1.0 | 93 | 1.00 | 0.84 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0224 [-0.0965, +0.0918]
- lineament_between_candidate_and_nearest_well: +0.0010 [-0.0213, +0.0523]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0033 [-0.0196, +0.0213]
- lineament_between_candidate_and_nearest_well: +0.0013 [-0.0009, +0.0037]

**rk35 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0191 [-0.0987, +0.1115]
- lineament_between_candidate_and_nearest_well: -0.0003 [-0.0243, +0.0526]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
