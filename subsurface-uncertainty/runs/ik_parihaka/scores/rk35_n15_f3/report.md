# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| rk35 | 0.165 | 1.811 | 0.163 | 0.769 | 0.72 | 51/302 | 31.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (rk35): Brier 0.0512, ECE 0.0528, reservoir fraction 0.036.

Reliability (rk35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 233 | 0.00 | 0.13 |
| 0.2-0.3 | 6 | 0.25 | 1.00 |
| 0.3-0.4 | 12 | 0.34 | 0.58 |
| 0.4-0.5 | 5 | 0.44 | 0.60 |
| 0.5-0.6 | 5 | 0.54 | 0.60 |
| 0.6-0.7 | 3 | 0.62 | 1.00 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.85 | 0.83 |
| 0.9-1.0 | 29 | 0.99 | 0.72 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**rk35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0468 [-0.0010, +0.1850]
- lineament_between_candidate_and_nearest_well: +0.0006 [-0.0449, +0.0753]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**rk35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0272 [-0.0024, +0.1047]
- lineament_between_candidate_and_nearest_well: +0.0318 [-0.0208, +0.1334]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
