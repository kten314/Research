# Scores, fold 2

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 40 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.069 | 0.644 | 0.081 | 0.935 | 0.96 | 104/348 | 13.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.263 | 0.719 | 0.272 | 0.500 | 0.94 | 348/348 | 104.0 | constant = well success rate |
| nearest | 0.254 | 0.700 | 0.262 | 0.718 | 0.63 | 347/348 | 103.6 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 88/348 | 0.0 | truth |

Candidates 348, base rate 0.25, oracle payoff 52.8.

Voxel level (rk35): Brier 0.0266, ECE 0.0261, reservoir fraction 0.056.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 218 | 0.00 | 0.03 |
| 0.1-0.2 | 11 | 0.15 | 0.00 |
| 0.2-0.3 | 3 | 0.25 | 0.00 |
| 0.3-0.4 | 12 | 0.35 | 0.00 |
| 0.4-0.5 | 2 | 0.44 | 0.00 |
| 0.5-0.6 | 4 | 0.55 | 0.00 |
| 0.6-0.7 | 10 | 0.69 | 0.50 |
| 0.7-0.8 | 5 | 0.75 | 0.40 |
| 0.8-0.9 | 4 | 0.84 | 0.75 |
| 0.9-1.0 | 79 | 1.00 | 0.90 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0127 [-0.0170, +0.0439]
- lineament_between_candidate_and_nearest_well: -0.0227 [-0.0383, -0.0126] *

**nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0129 [+0.0061, +0.0191] *
- lineament_between_candidate_and_nearest_well: +0.0036 [+0.0001, +0.0053] *

**rk35 minus nearest** (348 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0002 [-0.0227, +0.0306]
- lineament_between_candidate_and_nearest_well: -0.0263 [-0.0421, -0.0136] *

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
