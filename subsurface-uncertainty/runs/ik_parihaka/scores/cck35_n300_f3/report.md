# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 300 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| cck35 | 0.089 | 0.312 | 0.079 | 0.946 | 0.80 | 78/302 | 14.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.200 | 0.590 | 0.045 | 0.500 | 0.00 | 0/302 | 49.2 | constant = well success rate |
| nearest | 0.171 | 0.518 | 0.095 | 0.849 | 0.83 | 10/302 | 43.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 82/302 | 0.0 | truth |

Candidates 302, base rate 0.27, oracle payoff 49.2.

Voxel level (cck35): Brier 0.0548, ECE 0.0554, reservoir fraction 0.036.

Reliability (cck35):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 177 | 0.02 | 0.01 |
| 0.1-0.2 | 18 | 0.15 | 0.22 |
| 0.2-0.3 | 10 | 0.25 | 0.40 |
| 0.3-0.4 | 19 | 0.35 | 0.37 |
| 0.4-0.5 | 9 | 0.44 | 1.00 |
| 0.5-0.6 | 12 | 0.53 | 0.83 |
| 0.6-0.7 | 10 | 0.66 | 0.90 |
| 0.7-0.8 | 10 | 0.75 | 1.00 |
| 0.8-0.9 | 18 | 0.83 | 0.83 |
| 0.9-1.0 | 19 | 0.96 | 0.68 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**cck35** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0021 [-0.0232, +0.0649]
- lineament_between_candidate_and_nearest_well: -0.0283 [-0.0625, +0.0024]

**nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0022 [-0.0119, +0.0722]
- lineament_between_candidate_and_nearest_well: -0.0416 [-0.0899, +0.0020]

**cck35 minus nearest** (302 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0001 [-0.0531, +0.0438]
- lineament_between_candidate_and_nearest_well: +0.0134 [-0.0002, +0.0272]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
