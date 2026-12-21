# Scores, fold 3

Success rule: ≥ 20 reservoir samples in bodies with footprint ≥ 25 traces, window [0, 255]. Drill if P > C/V = 0.40. Conditioning wells: 5 (campaign).

| model | Brier ↓ | log loss ↓ | ECE ↓ | AUC ↑ | top-20% hit ↑ | drilled | regret ↓ | method |
|---|---|---|---|---|---|---|---|---|
| ccs40 | 0.225 | 0.867 | 0.141 | 0.577 | 0.39 | 0/330 | 58.2 | realizations (n=16), full success rule incl. connectivity |
| prior | 0.216 | 0.631 | 0.094 | 0.500 | 1.00 | 0/330 | 58.2 | constant = well success rate |
| nearest | 0.215 | 0.627 | 0.221 | 1.000 | 1.00 | 0/330 | 58.2 | distance-only decay, L = 30.0 traces |
| oracle | 0.000 | 0.000 | 0.000 | 1.000 | 1.00 | 97/330 | 0.0 | truth |

Candidates 330, base rate 0.29, oracle payoff 58.2.

Voxel level (ccs40): Brier 0.0867, ECE 0.0709, reservoir fraction 0.101.

Reliability (ccs40):

| bin | n | mean P | observed |
|---|---|---|---|
| 0.0-0.1 | 83 | 0.05 | 0.20 |
| 0.1-0.2 | 176 | 0.16 | 0.31 |
| 0.2-0.3 | 54 | 0.25 | 0.35 |
| 0.3-0.4 | 17 | 0.32 | 0.41 |

## Thesis test
Squared error per candidate regressed on standardized covariates; 95% CI from a bootstrap over test blocks. **Read the `minus nearest` rows first:** they regress the model's error *minus* the distance-only reference's error, so effects of location alone cancel. The thesis predicts a *negative* coefficient on the fault and imaging terms there (the model gains most where geology, not distance, matters). Absolute rows are confounded: covariates also track the local success rate.

**ccs40** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0469 [-0.6968, +0.3475]
- lineament_between_candidate_and_nearest_well: +0.0468 [-0.0068, +0.1087]

**nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: -0.0475 [-0.5456, +0.2945]
- lineament_between_candidate_and_nearest_well: +0.0424 [-0.0061, +0.0879]

**ccs40 minus nearest** (330 candidates, 4 blocks):

- log_distance_to_nearest_well: +0.0006 [-0.1512, +0.0452]
- lineament_between_candidate_and_nearest_well: +0.0044 [-0.0021, +0.0207]

`*` = CI excludes zero. With few test blocks per fold, pool folds before drawing conclusions.
