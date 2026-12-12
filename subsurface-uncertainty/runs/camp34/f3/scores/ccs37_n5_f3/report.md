# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs37 | 0.278 | 0.748 | 0.276 | 0.392 | 0.23 | 231/330 | 95.6 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs37): Brier 0.0933, ECE 0.0655, reservoir fraction 0.101.

Reliability (ccs37):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.1-0.2 | 18 | 0.16 | 0.11 |
| 0.2-0.3 | 18 | 0.25 | 0.17 |
| 0.3-0.4 | 63 | 0.35 | 0.59 |
| 0.4-0.5 | 37 | 0.44 | 0.41 |
| 0.5-0.6 | 119 | 0.54 | 0.21 |
| 0.6-0.7 | 74 | 0.64 | 0.19 |
| 0.7-0.8 | 1 | 0.75 | 1.00 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs37** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0732 [+0.0191, +0.1596] *
- lineament_between_candidate_and_nearest_well: +0.0017 [-0.0076, +0.0520]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**ccs37 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.1207 [-0.1558, +0.6931]
- lineament_between_candidate_and_nearest_well: -0.0406 [-0.0605, +0.0013]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
