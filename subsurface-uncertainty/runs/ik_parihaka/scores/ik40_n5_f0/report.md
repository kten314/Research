# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 5 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik40 | 0.055 | 0.222 | 0.165 | 0.997 | 0.96 | 64/266 | 2.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.171 | 0.525 | 0.018 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.169 | 0.521 | 0.077 | 0.425 | 0.32 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik40): Brier 0.0385, ECE 0.0434, reservoir fraction 0.035.

Reliability (ik40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 91 | 0.03 | 0.00 |
| 0.1-0.2 | 58 | 0.16 | 0.00 |
| 0.2-0.3 | 33 | 0.25 | 0.00 |
| 0.3-0.4 | 20 | 0.33 | 0.00 |
| 0.4-0.5 | 1 | 0.44 | 0.00 |
| 0.5-0.6 | 21 | 0.54 | 0.81 |
| 0.6-0.7 | 23 | 0.65 | 0.96 |
| 0.7-0.8 | 13 | 0.75 | 1.00 |
| 0.8-0.9 | 6 | 0.84 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik40** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0047 [-0.0180, +0.0235]
- lineament_between_candidate_and_nearest_well: -0.0203 [-0.0254, +0.0092]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0936 [-0.2096, +0.0013]
- lineament_between_candidate_and_nearest_well: -0.0819 [-0.1000, +0.0094]

**ik40 minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0984 [+0.0100, +0.1916] *
- lineament_between_candidate_and_nearest_well: +0.0615 [-0.0056, +0.0746]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
