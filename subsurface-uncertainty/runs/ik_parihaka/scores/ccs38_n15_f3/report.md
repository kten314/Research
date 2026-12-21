# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs38 | 0.211 | 2.062 | 0.216 | 0.704 | 0.55 | 14/302 | 41.8 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.203 | 0.600 | 0.072 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.197 | 0.583 | 0.193 | 0.827 | 0.68 | 0/302 | 49.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (ccs38): Brier 0.0428, ECE 0.0439, reservoir fraction 0.036.

Reliability (ccs38):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 257 | 0.01 | 0.20 |
| 0.1-0.2 | 17 | 0.15 | 0.47 |
| 0.2-0.3 | 5 | 0.25 | 0.80 |
| 0.3-0.4 | 9 | 0.34 | 0.67 |
| 0.4-0.5 | 3 | 0.44 | 1.00 |
| 0.5-0.6 | 4 | 0.50 | 0.75 |
| 0.6-0.7 | 5 | 0.65 | 1.00 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |
| 0.8-0.9 | 1 | 0.88 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs38** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0501 [+0.0001, +0.1910] *
- lineament_between_candidate_and_nearest_well: -0.0102 [-0.1169, +0.0605]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0196 [-0.0169, +0.0778]
- lineament_between_candidate_and_nearest_well: -0.0312 [-0.0957, +0.0476]

**ccs38 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0305 [-0.0018, +0.1146]
- lineament_between_candidate_and_nearest_well: +0.0209 [-0.0489, +0.0335]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
