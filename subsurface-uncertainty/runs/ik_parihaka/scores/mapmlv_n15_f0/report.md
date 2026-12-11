# Scores, fold 0

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [320, 600]. Drill if P > C/V = 0.40. Conditioning wells: 15 (random).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ik_mapmlv | 0.095 | 0.673 | 0.104 | 0.907 | 0.74 | 59/266 | 15.4 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.178 | 0.551 | 0.085 | 0.500 | 0.00 | 0/266 | 34.8 | constant = well success rate |
| nearest | 0.173 | 0.533 | 0.084 | 0.769 | 0.66 | 0/266 | 34.8 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 58/266 | -0.0 | truth |

Candidates 266, base rate 0.22, oracle payoff 34.8.

Voxel level (ik_mapmlv): Brier 0.0508, ECE 0.0569, reservoir fraction 0.035.

Reliability (ik_mapmlv):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 123 | 0.03 | 0.02 |
| 0.1-0.2 | 58 | 0.14 | 0.00 |
| 0.2-0.3 | 11 | 0.25 | 0.09 |
| 0.3-0.4 | 15 | 0.34 | 0.73 |
| 0.4-0.5 | 5 | 0.44 | 0.80 |
| 0.5-0.6 | 8 | 0.53 | 0.75 |
| 0.6-0.7 | 9 | 0.66 | 0.67 |
| 0.7-0.8 | 3 | 0.75 | 1.00 |
| 0.8-0.9 | 14 | 0.84 | 0.71 |
| 0.9-1.0 | 20 | 0.98 | 0.70 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ik_mapmlv** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0178 [-0.0986, +0.0499]
- lineament_between_candidate_and_nearest_well: -0.0091 [-0.0450, +0.0239]

**nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0231 [-0.2376, +0.1055]
- lineament_between_candidate_and_nearest_well: -0.0439 [-0.1055, +0.0002]

**ik_mapmlv minus nearest** (266 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0053 [-0.0591, +0.1337]
- lineament_between_candidate_and_nearest_well: +0.0348 [-0.0010, +0.0605]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
