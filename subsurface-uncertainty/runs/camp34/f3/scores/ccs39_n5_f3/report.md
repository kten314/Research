# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs39 | 0.252 | 0.699 | 0.154 | 0.460 | 0.21 | 211/330 | 78.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs39): Brier 0.0907, ECE 0.0718, reservoir fraction 0.101.

Reliability (ccs39):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 5 | 0.17 | 0.20 |
| 0.2-0.3 | 15 | 0.25 | 0.20 |
| 0.3-0.4 | 99 | 0.35 | 0.29 |
| 0.4-0.5 | 79 | 0.44 | 0.39 |
| 0.5-0.6 | 100 | 0.52 | 0.28 |
| 0.6-0.7 | 26 | 0.65 | 0.15 |
| 0.7-0.8 | 6 | 0.75 | 0.17 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs39** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0216 [-0.1573, +0.0796]
- lineament_between_candidate_and_nearest_well: +0.0122 [-0.0013, +0.0532]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**ccs39 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0259 [-0.2192, +0.4014]
- lineament_between_candidate_and_nearest_well: -0.0302 [-0.0452, +0.0079]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
