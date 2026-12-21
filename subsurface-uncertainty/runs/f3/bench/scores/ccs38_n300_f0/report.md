# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.099 | 0.858 | 0.095 | 0.825 | 0.76 | 67/338 | 21.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.185 | 0.558 | 0.086 | 0.500 | 0.50 | 0/338 | 46.8 | constant = well success rate |
| nearest | 0.166 | 0.517 | 0.156 | 0.850 | 0.68 | 26/338 | 35.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 78/338 | 0.0 | truth |

Candidates 338, base rate 0.23, oracle payoff 46.8.

Voxel level (ccs38): Brier 0.0256, ECE 0.0225, reservoir fraction 0.037.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 215 | 0.01 | 0.10 |
| 0.1-0.2 | 26 | 0.16 | 0.00 |
| 0.2-0.3 | 7 | 0.25 | 0.00 |
| 0.3-0.4 | 23 | 0.34 | 0.22 |
| 0.4-0.5 | 3 | 0.44 | 0.00 |
| 0.5-0.6 | 10 | 0.54 | 0.40 |
| 0.6-0.7 | 10 | 0.66 | 0.60 |
| 0.7-0.8 | 4 | 0.75 | 1.00 |
| 0.8-0.9 | 13 | 0.84 | 0.85 |
| 0.9-1.0 | 27 | 0.99 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0206 [-0.0700, +0.0454]
- lineament_between_candidate_and_nearest_well: +0.0300 [-0.0317, +0.0950]

**nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0143 [-0.0519, +0.0025]
- lineament_between_candidate_and_nearest_well: +0.0153 [-0.0067, +0.0371]

**ccs38 minus nearest** (338 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0063 [-0.0497, +0.0633]
- lineament_between_candidate_and_nearest_well: +0.0147 [-0.0292, +0.0609]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
